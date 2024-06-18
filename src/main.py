import uuid
import re
import aiosqlite
from src.conf.paths import DATABASE_FOLDER

def validate_cpf(cpf):
    if cpf:
        if len(cpf) >= 11 and len(cpf) <= 14:
            # cleaning cpf
            cpf = cpf.replace('.', '').replace('.', '').replace('-', '').replace(" ", "")
            
            if not all(c == cpf[0] for c in cpf):
                try:
                    d1, d2 = 0, 0
                    dg1, dg2, rest = 0, 0, 0
                    digito = 0
                    
                    for nCount in range(1, len(cpf) - 1):
                        digito = int(cpf[nCount - 1:nCount])
                        d1 = d1 + (11 - nCount) * digito
                        d2 = d2 + (12 - nCount) * digito
                    
                    rest = (d1 % 11)
                    dg1 = 0 if rest < 2 else 11 - rest
                    d2 += 2 * dg1
                    rest = (d2 % 11)
                    dg2 = 0 if rest < 2 else 11 - rest
                    
                    nDigVerific = cpf[len(cpf) - 2:len(cpf)]
                    nDigResult = f"{dg1}{dg2}"
                    return nDigVerific == nDigResult
                except Exception as e:
                    print(f"Erro !{e}")
                    return False
            else:
                return False
        else:
            return False
    else:
        return False

async def signup(input):
    connection = await aiosqlite.connect(f"{DATABASE_FOLDER}/app.db")
    try:
        id = str(uuid.uuid4())

        async with connection.execute("SELECT * FROM cccat14_account WHERE email = ?", (input['email'],)) as cursor:
            acc = await cursor.fetchone()

        if not acc:
            if re.match(r'[a-zA-Z]+ [a-zA-Z]+', input['name']):
                if re.match(r'^(.+)@(.+)$', input['email']):
                    if validate_cpf(input['cpf']):
                        if input['isDriver']:
                            if re.match(r'[A-Z]{3}[0-9]{4}', input['carPlate']):
                                await connection.execute("INSERT INTO cccat14_account (account_id, name, email, cpf, car_plate, is_passenger, is_driver) VALUES (?, ?, ?, ?, ?, ?, ?)", (id, input['name'], input['email'], input['cpf'], input['carPlate'], bool(input['isPassenger']), bool(input['isDriver'])))
                                await connection.commit()
                                obj = {
                                    'accountId': id
                                }
                                return obj
                            else:
                                # invalid car plate
                                return -5
                        else:
                            await connection.execute("INSERT INTO cccat14_account (account_id, name, email, cpf, car_plate, is_passenger, is_driver) VALUES (?, ?, ?, ?, ?, ?, ?)", (id, input['name'], input['email'], input['cpf'], input['carPlate'], bool(input['isPassenger']), bool(input['isDriver'])))
                            await connection.commit()
                            obj = {
                                'accountId': id
                            }
                            return obj
                    else:
                        # invalid cpf
                        return -1
                else:
                    # invalid email
                    return -2
            else:
                # invalid name
                return -3
        else:
            # already exists
            return -4
    finally:
        await connection.close()