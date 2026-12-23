"""Run with python3 -m unittest discover -s tests."""
import importlib.util
import pathlib
import shutil
import subprocess
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / 'checkpoint.py'
spec = importlib.util.spec_from_file_location('checkpoint', SCRIPT)
checkpoint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checkpoint)


def sample():
    return [
        '## G1 | Outcome\n',
        '## C1 | G1 | complete | Challenge\n- [x] A1 | Observable result | records/proof file.txt\n',
        '## P1 | C1 | active | Product\n',
        '## 2026-12-12 | Handoff\n**Scope** G1 C1 P1\n**Baseline** Initial\n'
        '**Acceptance** A1\n**Result** Done\n**Evidence** records/proof file.txt\n**Next** Review\n',
    ]


class TemporaryProject(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = pathlib.Path(self.temp.name).resolve()
        (self.root / 'records').mkdir()
        (self.root / 'records/proof file.txt').write_text('observed output', encoding='utf-8')

    def check(self, texts):
        return checkpoint.parse(texts, self.root)

class StructuralTests(TemporaryProject):
    def test_indented_checks_cannot_hide_open_work(self):
        for prefix in ('  - ', '* ', '+ ', '1. '):
            texts = sample()
            texts[1] += prefix + '[ ] A2 | Unresolved | -\n'
            with self.assertRaises(checkpoint.Invalid):
                self.check(texts)

    def test_normal_link_bullet(self):
        texts = sample()
        texts[0] += '- [Reference](brief.md)\n'
        self.check(texts)

    def test_valid_and_empty(self):
        self.assertEqual(len(self.check(sample())[3]), 1)
        self.assertIsNone(self.check(['Template\n'] * 4))

    def test_malformed(self):
        changes = [(0, '## G1 | A\n## G1 | B'), (1, '## C1 | G9 | active | A\n- [ ] A1 | Test | -'),
                   (2, '## P1 | C9 | active | A'), (3, '## 2026-12-12 | Missing fields')]
        for index, replacement in changes:
            with self.subTest(index=index):
                texts = sample()
                texts[index] = replacement
                with self.assertRaises(checkpoint.Invalid):
                    self.check(texts)

    def test_scope_and_empty_heading(self):
        for scope in ('G1 C1', 'G1 C1 P1 P2'):
            texts = sample()
            texts[3] = texts[3].replace('G1 C1 P1', scope)
            with self.assertRaises(checkpoint.Invalid):
                self.check(texts)
        texts = sample()
        texts[0] += '## G2 | Other goal\n'
        texts[3] = texts[3].replace('G1 C1 P1', 'G2 C1 P1')
        with self.assertRaisesRegex(checkpoint.Invalid, 'not linked'):
            self.check(texts)
        texts[3] = '## \n'
        with self.assertRaisesRegex(checkpoint.Invalid, 'empty progress heading'):
            self.check(texts)

    def test_missing_and_empty_evidence(self):
        proof = self.root / 'records/proof file.txt'
        proof.write_text('')
        with self.assertRaises(checkpoint.Invalid):
            self.check(sample())
        proof.unlink()
        with self.assertRaises(checkpoint.Invalid):
            self.check(sample())

    def test_unsafe_paths(self):
        for path in ('/tmp/proof', '../proof', 'https://example.org/proof', 'C:\\proof', '-'):
            with self.subTest(path=path):
                texts = sample()
                texts[1] = texts[1].replace('records/proof file.txt', path)
                with self.assertRaises(checkpoint.Invalid):
                    self.check(texts)

    def test_symlink_escape(self):
        with tempfile.TemporaryDirectory() as outside:
            proof = pathlib.Path(outside) / 'proof'
            proof.write_text('outside')
            (self.root / 'escape').symlink_to(proof)
            texts = sample()
            texts[1] = texts[1].replace('records/proof file.txt', 'escape')
            with self.assertRaises(checkpoint.Invalid):
                self.check(texts)

    def test_false_closure_and_no_auto_close(self):
        texts = sample()
        texts[1] = texts[1].replace('[x]', '[ ]').replace('records/proof file.txt', '-')
        with self.assertRaises(checkpoint.Invalid):
            self.check(texts)
        texts = sample()
        texts[1] = texts[1].replace('complete', 'active')
        self.assertEqual(self.check(texts)[1]['C1'][2], 'active')


@unittest.skipUnless(shutil.which('git'), 'Git is optional')
class GitTests(TemporaryProject):
    def git(self, *args):
        return subprocess.run(['git', '-C', str(self.root), *args], check=True, capture_output=True, text=True).stdout.strip()

    def write(self, root, texts):
        for name, text in zip(checkpoint.FILES, texts):
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding='utf-8')

    def baseline(self, subfolder=False):
        self.git('init')
        root = self.root / 'nested project' if subfolder else self.root
        self.write(root, sample())
        self.git('add', '.')
        self.git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-m', 'baseline')
        return root

    def test_unchanged_and_subfolder_drift(self):
        root = self.baseline(True)
        with self.assertRaisesRegex(checkpoint.Invalid, 'unchanged'):
            checkpoint.closeout(root, 'HEAD', checkpoint.parse(sample()))
        texts = sample()
        texts[3] = texts[3].replace('Handoff', 'New handoff')
        checkpoint.closeout(root, 'HEAD', checkpoint.parse(texts))
        for replacement in ('Changed observable result',):
            texts[1] = texts[1].replace('Observable result', replacement)
            with self.assertRaisesRegex(checkpoint.Invalid, 'Scope change'):
                checkpoint.closeout(root, 'HEAD', checkpoint.parse(texts))
        texts[3] += '**Scope change** Revised acceptance after review\n'
        checkpoint.closeout(root, 'HEAD', checkpoint.parse(texts))

    def test_reopened_and_removed_check(self):
        root = self.baseline()
        texts = sample()
        texts[3] = texts[3].replace('Handoff', 'Updated')
        texts[1] = texts[1].replace('complete', 'active').replace('A1', 'A2')
        with self.assertRaisesRegex(checkpoint.Invalid, 'Scope change'):
            checkpoint.closeout(root, 'HEAD', checkpoint.parse(texts))

    def test_reopen_with_same_id(self):
        root = self.baseline()
        texts = sample()
        texts[3] = texts[3].replace('Handoff', 'Updated')
        texts[1] = texts[1].replace('complete', 'active').replace('[x]', '[ ]').replace('records/proof file.txt','-')
        with self.assertRaisesRegex(checkpoint.Invalid, 'Scope change'):
            checkpoint.closeout(root, 'HEAD', checkpoint.parse(texts))

    def test_addition_requires_explanation(self):
        root = self.baseline()
        texts = sample()
        texts[0] += '## G2 | Added goal\n'
        texts[3] = texts[3].replace('Handoff', 'Expanded scope')
        with self.assertRaisesRegex(checkpoint.Invalid, 'Scope change'):
            checkpoint.closeout(root, 'HEAD', checkpoint.parse(texts))
        texts[3] += '**Scope change** Added goal after review\n'
        checkpoint.closeout(root, 'HEAD', checkpoint.parse(texts))

    def test_invalid_revision_and_empty_closeout(self):
        root = self.baseline()
        with self.assertRaises(checkpoint.Invalid):
            checkpoint.closeout(root, '--help', checkpoint.parse(sample()))
        with self.assertRaisesRegex(checkpoint.Invalid, 'EMPTY'):
            checkpoint.closeout(root, 'HEAD', None)


if __name__ == '__main__':
    unittest.main()
