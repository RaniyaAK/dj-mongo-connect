from mongoengine import Document,StringField,IntField

class Candidates (Document):
    name= StringField(max_length=100,required=True)
    age= IntField(required=True)

    def __str__ (self):
        return self.name