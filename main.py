import requests

def is_valid(text):
    if len(text) > 39 or text.startswith("-") or text.endswith("-") or "--" in text:
        return False
    return bool(text) and all(c.isascii() and (c.isalnum() or c == "-") for c in text)

def get_username():
    while True:
        name = input("Enter the username: ").strip()
        if is_valid(name):
            return name
        else:
            print("Username isn't valid. Please try again.")

def get_github_profile(username):
    response = requests.get(f"https://api.github.com/users/{username}", timeout = 10)
    return response


def extract_profile_data(response):
    info = response.json()
    login = info.get("login") or "Not listed"
    html_url = info.get("html_url") or "Not listed"
    name = info.get("name") or "Not listed"
    followers = info.get("followers")
    if followers is None:
        followers = "Not listed"
    public_repos = info.get("public_repos")
    if public_repos is None:
        public_repos = "Not listed"

    return login, public_repos, html_url, name, followers

def display_profile(login, public_repos, html_url, name, followers):
    print(f"""GitHub profile 
--------------------------------
Username : {login}
Name: {name}
Public Repositories : {public_repos}
Followers: {followers}
Profile URL: {html_url}""")


while True:
    try:
        username = get_username()
        response = get_github_profile(username)
        response.raise_for_status()
        login, public_repos, html_url, name, followers = extract_profile_data(response)
        display_profile(login, public_repos, html_url, name, followers)
        break

    except requests.exceptions.HTTPError as error:
        status_code = error.response.status_code

        if status_code == 404:
            print(f"User not found. status code: {status_code}")
            continue

        elif status_code == 403:
            print(f"Access forbidden or API rate limit exceeded. status code: {status_code}")
            break

        else:
            print(f"Something went wrong. status code: {status_code}")
            break

    except requests.exceptions.Timeout:
        print("The server takes too long to respond")
        break

    except requests.exceptions.ConnectionError:
        print("Internet connection problem")
        break

    except requests.exceptions.JSONDecodeError:
        print("The server returned an invalid response.")
        break