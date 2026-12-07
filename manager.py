
class HumanRepository:
    def __init__(self,database):
        self.database=database

    def add_1(self,human):
        quary="""
            INSERT INTO humans
            (first_name,last_name,email,relation,avatar)
            VALUES(?,?,?,?,?)

    """


        try:
            with self.database.connection:
                            self.database.connection.execute(
                                quary,
                                (
                                    human.first_name,
                                    human.last_name,
                                    human.email,
                                    human.relation,
                                    human.avatar,
                                    
                                )                                                         
                        )
        except Exception:
            print("Nemishavad")

    def add_2(self,PhoneNumber):
        quary="""
            INSERT INTO phone_number
            (number,type,human_id)
            VALUES(?,?,?)
    """
        try:
            with self.database.connection:
                            self.database.connection.execute(
                                quary,
                                (
                                    PhoneNumber.number,
                                    PhoneNumber.type,
                                    PhoneNumber.human_id            
                                )                                                         
                        )
        except Exception:
            print("Nemishavad")

    def add_3(self,Address):
        quary="""
            INSERT INTO address
            (human_id,city,street,alley,zipcode)
            VALUES(?,?,?,?,?)
    """
        try:
            with self.database.connection:
                            self.database.connection.execute(
                                quary,
                                (
                                    Address.human_id,
                                    Address.city,
                                    Address.street,
                                    Address.alley,
                                    Address.zipcode           
                                )                                                         
                        )
        except Exception:
            print("Nemishavad")


    def get_all_1(self):
        quary="SELECT * FROM humans"
        cursor=self.database.connection.execute(quary)
        return cursor.fetchall()        

    def get_all_2(self):
        quary="SELECT * FROM phone_number"
        cursor=self.database.connection.execute(quary)
        return cursor.fetchall()

    def get_all_3(self):
        quary="SELECT * FROM address"
        cursor=self.database.connection.execute(quary)
        return cursor.fetchall()

    def delete_1 (self,human_id):
        quary="DELETE FROM humans WHERE id=?"
        with self.database.connection:
            self.database.connection.execute(quary,(human_id,))

    def delete_2(self,phone_id):
        quary="DELETE FROM phone_number WHERE id=?"
        with self.database.connection:
            self.database.connection.execute(quary,(phone_id,))

    def delete_3(self,address_id):
        quary="DELETE FROM address WHERE id=?"
        with self.database.connection:
            self.database.connection.execute(quary,(address_id,))


    def update_email(self,human_id,new_email):
        quary="UPDATE humans SET email=? WHERE id = ?"
        with self.database.connection:
            self.database.connection.execute(quary,(new_email,human_id))

    def update(self,human_id,**kwargs):
        allowed_fields={
            "first_name",
            "last_name",
            "email",
            "relation",
            "avatar"
        }
        for field in kwargs:
            if field not in allowed_fields:
                raise ValueError ("Invalid field")

        if not kwargs:
            return False

        set_clause=" , " .join(
             f"{field}=?" for field in kwargs 
        )     
        values=list(kwargs.values())
        values.append(human_id)

        quary=f"""
        UPDATE humans
        SET {set_clause}
        WHERE id=?
        """

        with self.database.connection:
            cursor=self.database.connection.execute(
                quary,
                values
            )
        return cursor.rowcount>0

    