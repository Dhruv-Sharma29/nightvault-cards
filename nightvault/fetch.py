"""The one GitHub API call: everything every card needs, in a single GraphQL query."""
import json, sys, urllib.error, urllib.request

# ponytail: top 100 owned repos by stars; star and language totals miss the long tail past that.
QUERY = """query($u:String!){user(login:$u){login name
followers{totalCount} pullRequests{totalCount} issues{totalCount}
pinnedItems(first:6,types:REPOSITORY){nodes{...on Repository{name description stargazerCount forkCount primaryLanguage{name}}}}
repositories(ownerAffiliations:OWNER,isFork:false,first:100,orderBy:{field:STARGAZERS,direction:DESC}){
totalCount nodes{stargazerCount languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}
contributionsCollection{totalCommitContributions restrictedContributionsCount
contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount contributionLevel}}}}}}"""


def unwrap(body):
    """Accept a raw GraphQL response or a bare user object (for --data)."""
    if "errors" in body:
        sys.exit(f"GitHub API error: {body['errors']}")
    user = body.get("data", {}).get("user") if "data" in body else body
    if not user:
        sys.exit("GitHub user not found")
    return user


def user(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"u": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "nightvault-cards"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return unwrap(json.load(r))
    except urllib.error.HTTPError as e:  # never echo the request: it carries the token
        sys.exit(f"GitHub API returned HTTP {e.code}")
