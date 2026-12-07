

class Human:
    def __init__(self,first_name,last_name,email,relation,avatar=None):
        self.first_name=first_name
        self.last_name=last_name
        self.email=email
        self.relation=relation
        self.avatar=avatar


    def __str__(self):
        return f"name:{self.first_name} {self.last_name} \n email:{self.email}"


class PhoneNumber:
    def __init__(self,number,type,human_id):
        self.number=number
        self.type=type
        self.human_id=human_id

    def __str__(self):
        return f"phon number:{self.number} \n phone type:{self.type}"


class Address:
    def __init__(self,human_id,city,street,alley=None,zipcode=None):
        self.human_id=human_id
        self.city=city
        self.street=street
        self.alley=alley
        self.zipcode=zipcode


    def __str__(self):
        return f"full address:{self.city},{self.street},{self.alley},{self.zipcode}"
    