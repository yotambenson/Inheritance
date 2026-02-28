class person( object ):
    def __init__( self, name, id_number, ):
        self.name = name
        self.id_number = id_number

    def display( self ):
        print( "Name: ", self.name )
        print( "ID Number: ", self.id_number )

class employee( person ):
    def __init__( self, name, id_number, salary, post ):
        person.__init__( self, name, id_number )
        self.name = name
        self.salary = salary
        self.post = post

    def display( self ):
        person.display( self )
        print( "Salary: ", self.salary )
        print( "Post: ", self.post )
        print( "Name: ", self.name )

        person.__init__( self, self.name, self.id_number )

a = employee( "Rahul", 886012, 200000, "Intern" )
a.display()