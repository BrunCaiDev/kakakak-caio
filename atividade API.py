import requests


response = requests.get('http://172.25.253.124:5000/alunos')
response.raise_for_status()
if response.status_code == 200:
    print('Conexão realizada com sucesso ! 😁')
else:
    print(f'Erro na requisição ao servidor indicado: 🗒️  {response.status_code} ')


informações = {
            
            'nome': 'Caio Bruno',
            'email': 'amebamaior@gmail.com',
            
}

response = requests.post('http://172.25.253.124:5000/alunos', json=informações)


# response = requests.get('http://172.25.253.124:5000/alunos', params={'userId': 1})



print(response.status_code)
print(response.json())

