"""Run the BoDi competency questions on a graph.

Usage:
  python run_cq.py ../evangelisti_1849.ttl            # on an RDF file (Turtle, N-Triples, ...)
  python run_cq.py --endpoint https://host/sparql      # on a SPARQL endpoint

Each cqNN.rq file in this folder is run in order; the script prints the number of
answers, the execution time and the first rows. Queries that refer to a specific
record, folder or work use IRIs of the Fondo Evangelisti sample: replace them to
run the questions on another BoDi graph.
"""
import sys, time, json, glob, os, urllib.request, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))

def run_file(path, queries):
    from rdflib import Graph
    g = Graph().parse(path)
    for name, q in queries:
        t = time.time(); rows = list(g.query(q)); dt = time.time() - t
        report(name, [[str(x) if x is not None else None for x in r] for r in rows], dt)

def run_endpoint(url, queries):
    for name, q in queries:
        data = urllib.parse.urlencode({"query": q}).encode()
        req = urllib.request.Request(url, data=data, headers={"Accept": "application/sparql-results+json"})
        t = time.time()
        with urllib.request.urlopen(req) as resp:
            res = json.load(resp)
        dt = time.time() - t
        vars_ = res["head"]["vars"]
        rows = [[b.get(v, {}).get("value") for v in vars_] for b in res["results"]["bindings"]]
        report(name, rows, dt)

def report(name, rows, dt):
    print(f"== {name}: {len(rows)} answers ({dt:.2f} s)")
    for r in rows[:3]:
        print("   ", [x[:70] if x else x for x in r])

if __name__ == "__main__":
    queries = [(os.path.basename(p)[:-3], open(p, encoding="utf-8").read())
               for p in sorted(glob.glob(os.path.join(HERE, "cq*.rq")))]
    if len(sys.argv) == 3 and sys.argv[1] == "--endpoint":
        run_endpoint(sys.argv[2], queries)
    elif len(sys.argv) == 2:
        run_file(sys.argv[1], queries)
    else:
        print(__doc__)
