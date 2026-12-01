import requests
BASE_URL = "https://jsonplaceholder.typicode.com"

def expalin_status(code):
    messages = {
        200: "ok",
        201: "created",
        400: "bad request",
        401: "unauthorized",
        404: "not found",
        500: "internal server error",

    }
    return messages.get(code,"unknown status")

def main():
    response = requests.get(f"{BASE_URL}/users")
    users = response.json()
    for user in users[:5]:
        print(f"{user['id']} - {user['name']}-{user['email']}")
    print("...")


    new_post = {"title":"foo","body":"bar","userId": 1}
    response = requests.post(f"{BASE_URL}/posts",json=new_post)
    print(f"post:{response.status_code}, id:{response.json()['id']}")

    put_response = requests.put(
        f"{BASE_URL}/posts/1",
        json={"id": 1, "title": "updated","body":"updated body","userId":1},
    )    
    patch_response = requests.patch(
        f"{BASE_URL}/posts/1", json={"title":"patched title"}
    )
    delete_response = requests.delete(f"{BASE_URL}/posts/1")
    print(
        f"PUT: {put_response.status_code} | "
        f"PATCH: {patch_response.status_code}  | "
        f"DELETE :{delete_response.status_code}"
    )

    response= requests.get(f"{BASE_URL}/posts/9999")
    print(
        f"GET / posts/9999 -> {response.status_code}"
        f"{expalin_status(response.status_code)}"
    )

if __name__ =="__main__" :
    main()    