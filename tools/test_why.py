"""python3 -m unittest discover tools"""
import pathlib
import subprocess
import sys
import tempfile
import unittest

WHY = str(pathlib.Path(__file__).resolve().parent.parent / "why.py")


def why(*args, stdin=None):
    return subprocess.run([sys.executable, WHY, *args], capture_output=True, text=True, encoding="utf-8", input=stdin, timeout=30)


class Why(unittest.TestCase):
    def test_message(self):
        done = why("KeyError: 'name'")
        self.assertEqual(done.returncode, 0)
        self.assertIn("no such key", done.stderr)

    def test_message_in_several_words(self):
        self.assertIn("server address", why("remote", "origin", "already", "exists").stderr)

    def test_pipe_repeats_the_text(self):
        done = why(stdin="TypeError: names.map is not a function\n")
        self.assertIn("names.map", done.stdout)
        self.assertIn("not a function", done.stderr)

    def test_runs_a_program_and_keeps_its_exit_code(self):
        with tempfile.TemporaryDirectory() as folder:
            app = pathlib.Path(folder, "app.py")
            app.write_text("import sys\nprint('before')\n[][1]\n")
            done = why(sys.executable, str(app))
            self.assertEqual((done.returncode, done.stdout.strip()), (1, "before"))
            self.assertIn("Traceback", done.stderr)
            self.assertIn("names[-1]", done.stderr)
            app.write_text("import sys\nprint('KeyError: 1', file=sys.stderr)\nsys.exit(0)\n")
            self.assertNotIn("Works:", why(sys.executable, str(app)).stderr)  # it worked: stay quiet

    def test_unknown(self):
        done = why("everything is on fire")
        self.assertEqual(done.returncode, 1)
        self.assertIn("don't know", done.stderr)


if __name__ == "__main__":
    unittest.main()
