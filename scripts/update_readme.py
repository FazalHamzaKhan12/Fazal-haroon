"""Refreshes the auto-generated blocks in README.md (stdlib only).
Blocks: <!--START_SECTION:name--> ... <!--END_SECTION:name-->
  projects : live stars/forks for flagship open-source repos (GitHub API)
  numbers  : live GitHub totals (followers, public repos, stars, forks)
"""
import json, os, re, urllib.request, pathlib

USER = "Fazal-haroon"

FLAGSHIP = [
    ("Fazal-haroon/microservice-spring-boot", "Distributed microservices reference architecture with Spring Boot & Spring Cloud", "Java · Spring Cloud"),
    ("Fazal-haroon/spring-boot-security-jwt", "Stateless JWT authentication & role-based authorization with Spring Security", "Java · Security"),
    ("Fazal-haroon/spring-boot-resilience4j", "Fault-tolerant microservices using circuit breakers, retries & rate limiters", "Java · Resilience4j"),
    ("Fazal-haroon/spring-boot-postgresqlDocker", "Containerized Spring Boot & PostgreSQL backend with Docker Compose", "Java · Docker"),
    ("Fazal-haroon/docker-jenkins-integration-sample", "Automated CI/CD build & container deployment pipeline with Docker & Jenkins", "Docker · Jenkins"),
    ("Fazal-haroon/fullstack-eCommerce", "End-to-end full-stack eCommerce platform with Angular frontend & Spring Boot API", "Angular · Spring Boot"),
]

ROOT = pathlib.Path(__file__).resolve().parent.parent
STATS = ROOT / "stats.json"
README = ROOT / "README.md"

def get(url, json_=False):
    h = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) profile-updater"}
    if os.environ.get("GITHUB_TOKEN") and "api.github.com" in url:
        h["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
        data = r.read()
    return json.loads(data) if json_ else data

def fmt(n):
    return f"{n/1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)

def projects():
    rows = [
        "| Repository | Architecture / Purpose | Stack | ⭐ | 🍴 |",
        "| --- | --- | --- | ---: | ---: |",
    ]
    for full, pitch, stack in FLAGSHIP:
        try:
            d = get(f"https://api.github.com/repos/{full}", True)
            rows.append(
                f"| [**{d['name']}**]({d['html_url']}) | {pitch} | `{stack}` | "
                f"{fmt(d['stargazers_count'])} | {fmt(d['forks_count'])} |"
            )
        except Exception as e:
            print("skip repo", full, e)
    if len(rows) == 2:
        raise RuntimeError("no repos fetched")
    return "\n".join(rows)

def numbers():
    u = get(f"https://api.github.com/users/{USER}", True)
    repos = get(f"https://api.github.com/users/{USER}/repos?per_page=100", True)
    pub_repos = u.get("public_repos", len(repos))
    stars = sum(r.get("stargazers_count", 0) for r in repos)
    forks = sum(r.get("forks_count", 0) for r in repos)
    STATS.write_text(
        json.dumps({"repos": pub_repos, "stars": stars, "forks": forks, "followers": u.get("followers", 0)}, indent=2) + "\n",
        encoding="utf-8",
    )
    return (
        f"**{fmt(u.get('followers', 0))}** GitHub followers · **{pub_repos}** public repos · "
        f"**{fmt(stars)}** total stars · **{fmt(forks)}** forks"
    )

def replace(text, name, body):
    pat = re.compile(rf"(<!--START_SECTION:{name}-->)(.*?)(<!--END_SECTION:{name}-->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"marker {name} missing")
    return pat.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(3)}", text)

if __name__ == "__main__":
    t = README.read_text(encoding="utf-8")
    for name, fn in [("projects", projects), ("numbers", numbers)]:
        try:
            t = replace(t, name, fn())
            print(f"Section {name} refreshed.")
        except SystemExit:
            raise
        except Exception as e:
            print(f"{name} failed, keeping old block: {e}")
    README.write_text(t, encoding="utf-8")
    print("README updated successfully.")
