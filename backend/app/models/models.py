# Reference model structure for user

class user_model:
    def __init__(self,id,full_name,email,is_active,create_at):
        self.id=id
        self.full_name = full_name
        self.email = email
        self.is_active = is_active
        self.created_at = create_at
