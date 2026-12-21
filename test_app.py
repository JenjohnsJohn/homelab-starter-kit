import unittest
import app


class Tests(unittest.TestCase):
    def test_graph(self):
        self.assertEqual(app.layers({"web":["db"],"db":[],"nas":[]}), [["db","nas"],["web"]])
        for graph in [{"a":["x"]}, {"a":["b"],"b":["a"]}]:
            with self.assertRaises(ValueError):
                app.layers(graph)
