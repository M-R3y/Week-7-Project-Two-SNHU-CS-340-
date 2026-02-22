# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self,username,password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        #commenting out original hard coded user and pass
        #USER = 'aacuser' 
        #PASS = '1111' 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        # commenting out old connection for documentation purposes do not use
        #self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        
        # new connection username and password are hardcoded in script
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (username,password,HOST,PORT))
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # Create a method to return the next available record number for use in the create method
            
    # ***Complete this create method to implement the C in CRUD***
    def create(self, writeData):
        if writeData is not None: 
            try:
                self.database.animals.insert_one(writeData)  # data should be dictionary
                return True     #return true if insertion was successful
            except Exception:   
                return False    #return false if there was an error inserting data
        else: 
            return False        #writeData is empty

    # ***Create method to implement the R in CRUD***
    def read(self, readData):
        try:
            resultData = list(self.database.animals.find(readData))    #resultData = list of data read from DB
            return resultData
        except Exception:
            noData = []     
            return noData    #empty list will be returned
    
    # ***Update method to implement U in CRUD***
    # This method will update an entry in MongoDB
    def update(self, existingData, updateData):   
        # checks there is actual data to be update
        if existingData is not None:   
            try:
                # attempts to update the existingData utilizes "$set" which only updates specific fields 
                dataUpdated = self.database.animals.update_many(existingData, {"$set":updateData})
                # checks how many objects were modified and returns the count
                return dataUpdated.modified_count
            except Exception:
                # if an error occurs returns 0 to indicate 0 objects were updated
                return 0
        else:
            # if no data was present returns 0 to indicate no updates
            return 0
        
    # ***Delete method to implement D in CRUD***
    # This method will delete one or more entries from MongoDB
    def delete(self, deleteData):
        # checks there is data to be deleted
        if deleteData is not None:
            try:
                # attempts to delete the data which matches criteria entered in deleteData
                dataDeleted = self.database.animals.delete_many(deleteData)
                # returns the count of deleted entries
                return dataDeleted.deleted_count
            except Exception:
                # if an error occurs returns 0 to indicate nothing was deleted
                return 0
        else :
            # if no data was present returns 0 to indicate nothing was deleted
            return 0
        