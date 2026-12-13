import unittest
from engine import run

class ScenarioTests(unittest.TestCase):
    def test_scenarios(self):
        self.assertEqual(run('growth')['growth_percent'], '25.00')
        self.assertEqual([x['page'] for x in run('growth')['evidence']], [12, 14])
        self.assertEqual(run('missing')['status'], 'insufficient evidence')

    def test_unknown_scenario(self):
        with self.assertRaises(ValueError): run("unknown")

if __name__ == "__main__": unittest.main()
