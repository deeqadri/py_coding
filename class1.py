class myclass():

    def method(self):
        print("my class method1")
    
    def method2(self,message):
        print("my class method2",message)

def main():
    print('testing')
    v=myclass()
    v.method()
    v.method2("welcome to my domain")

if __name__ == '__main__': #“Only run this code if this file is being run directly, not imported into another file.”
    main()  