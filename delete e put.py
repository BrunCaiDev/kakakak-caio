import requests


#### delete
# url = ('http://172.25.253.124:5000/alunos')


# id = 2

# response = requests.delete(f"{url}/{id}")

# ===============================================

##### put

url = ('http://172.25.253.124:5000/put_alunos')


atual = {
            
        'nome': 'caiox',
        'email': '123emailfoda@gmail.com',
        'id': 3
}


id = 3

response = requests.put(f"{url}/{id}", json=atual )


print(response.status_code)
