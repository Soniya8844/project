
from database import Database
from models import Human
from models import PhoneNumber
from models import Address
from manager import HumanRepository

db=Database()
db.connect()

#create tabel
db.create_tabel_1()
db.create_tabel_2()
db.create_tabel_3()

repository=HumanRepository(db)

#create object
user_1=Human("soniya","khosrojerdi","soniyakhorojerdi@gmail.com","family")
phone_1=PhoneNumber("09120581698","mobile",1)
address_1=Address(1,"karaj","besat","niloofar","731")

#add information
repository.add_1(user_1)
repository.add_2(phone_1)
repository.add_3(address_1)

repository.update(1,first_name="sony",email="sony@gmail.com")

#get all
humans=repository.get_all_1()
phones=repository.get_all_2()
addresses=repository.get_all_3()

#show information
for human in humans:
    print(humans)

for phone in phones:
    print(phone)

for address in addresses:
    print(address)
