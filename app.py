from core import analyze
import web_common
EXAMPLE = {"csv": "date,category,revenue,cost\n2026-01-05,Software,1200,420\n2026-01-12,Services,850,500\n2026-02-02,Software,1500,480\n2026-02-15,Hardware,970,730\n2026-03-08,Services,1100,620\n2026-03-21,Software,1700,530"}
def run(data):
    return analyze(data.get("csv", ""))
web_common.EXAMPLE = EXAMPLE
web_common.run = run
if __name__ == "__main__":
    web_common.serve()
