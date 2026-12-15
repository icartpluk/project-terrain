import unittest
from sim import simulate
from timing import simulate_timed
from partial_observation import simulate_partial_observation

class VerificationTests(unittest.TestCase):
    def test_invalid_fault_ticks(self):
        for model in (simulate, simulate_timed):
            for tick in (True, False, 1.0, 1.5, float('nan'), float('inf'), '1', None, 0, -1):
                with self.subTest(model=model.__name__, tick=tick):
                    with self.assertRaises(ValueError):
                        model('estop', tick)

    def test_frame_observation_matches_position(self):
        grid = ('#########', '#S.....G#', '#########')
        for limit in (1, 30):
            result = simulate_partial_observation(grid, max_ticks=limit)
            for frame in result['frames']:
                x, y = frame['position']
                for j, row in enumerate(grid):
                    for i, cell in enumerate(row):
                        if abs(i-x)+abs(j-y) <= 1:
                            self.assertEqual(frame['known_map'][j][i], cell)
            self.assertEqual(result['known_map'], result['frames'][-1]['known_map'])
            self.assertEqual(sum(e['newly_observed_cells'] for e in result['events']), result['frames'][-1]['visible_cells']-result['frames'][0]['visible_cells'])
