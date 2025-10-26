import mysql.connector
import os
from datetime import datetime

conexao = mysql.connector.connect(
    host='localhost',
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASS'),
    database='bdcrud'
)

# servicos de cabelereiro e manicure
cursor = conexao.cursor()
#create
def create_user(name, age, service, date):
    cursor.execute(f'INSERT INTO users_services (user_name, user_age, user_service, user_date ) VALUES ({name}, {age}, {service}, {date})')
    conexao.commit()

name = input("Digite o nome do usuário: ")
age = int(input("Digite a idade do usuário: "))
service = input("Digite o serviço do usuário: ")
date_str = input("Digite a data do serviço (YYYY-MM-DD): ")
date = datetime.strptime(date_str, '%Y-%m-%d').date()

create_user(f'"{name}"', age, f'"{service}"', f'"{date}"')
print(f"Usuário {name}, com a idade de {age}, com o {service} escolhido e marcado para o dia {date} criado com sucesso.")

#read
def read_users():
    cursor.execute('SELECT * FROM users_services')
    resultado = cursor.fetchall()
    return resultado

for user in read_users():
        print(user)

#update
id_users = int(input("Digite o ID do usuário que deseja atualizar: "))

def update_user(new_name, new_age, new_service, new_date, id_users):
    cursor.execute(f'UPDATE users_services SET user_name = "{new_name}", user_age = {new_age}, user_service = "{new_service}", user_date = "{new_date}" WHERE users_services = {id_users}')
    conexao.commit()

new_name = input("Digite o novo nome do usuário: ")
new_age = int(input("Digite a nova idade do usuário: "))
new_service = input("Digite o novo serviço do usuário: ")
new_date_str = input("Digite a nova data do serviço (YYYY-MM-DD): ")
new_date = datetime.strptime(new_date_str, '%Y-%m-%d').date()

update_user(new_name, new_age, new_service, new_date, id_users)
print(f"Usuário atualizado para nome {new_name}, idade {new_age}, serviço {new_service} e data {new_date} com sucesso.")

#delete
def delete_user(id_users):
    cursor.execute(f'DELETE FROM users_services WHERE users_services  = {id_users}')
    conexao.commit()

ids_input = input("Digite os IDs dos usuários que deseja deletar (separados por vírgula, ex: 1,2,3): ")
ids_list = [int(id.strip()) for id in ids_input.split(',')]

for id_user in ids_list:
    delete_user(id_user)
    print(f"Usuário com ID {id_user} deletado com sucesso.")

cursor.close()
conexao.close()