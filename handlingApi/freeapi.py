import requests

def fetchUser ():
    url = "https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response = requests.get(url)
    data = response.json()
    # print(data)

    if data["success"] and "data" in data:
        user_data = data["data"]
        username  = user_data["login"]["username"]
        user_number = user_data["phone"]
        return username , user_number
    else:
        raise Exception("faild to fetch data")
if __name__ == "__main__":
    username , phone = fetchUser() 
    print("Name" , username)
    print("phone" , phone)