import os 
import pandas as pd

from dao.filedao import FileDao

class FileService:
    def __init__(self) :
       self.dao = FileDao() 
    def add_data(self,data):
        if data.dataset_name.strip()=="":
            print("name cant be null")
            return 
        return self.dao.save_data(data)
    def get_all_datasets(self):
        return self.dao.get_all_data()
    def get_dataset_by_id(self,dataset_id):
        if dataset_id <=0:
            print("invalid dataset id")
            return None
        return self.dao.get_data_by_id(dataset_id)
    def update_dataset(self,data):
        if data.dataset_name.strip()=="":
            print("name can't be null")
            return 
        return self.dao.update_data(data)
    def delete_dataset(self,dataset_id):
        if dataset_id<=0:
            print("invalid dataset id")
            return
        return self.dao.delete_data(dataset_id)
    def upload_file(self, file_path) :
        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError("File not found")
            ex=os.path.splitext(file_path)[1].lower()
            if ex==".csv":
                data=pd.read_csv(file_path,encoding="latin1")

                
            elif ex==".xlsx":#pip install openpyxl
                data=pd.read_excel(file_path)
            else:
                print("Unsupported file format")
                return None
            print("File retrieved successfully")
            if data.shape[0]==0:
                print('no rows found')
                return None
            elif data.shape[1]==0:
                print("no col found")
                return None
            return data
        except FileNotFoundError as e:
            print("File not found:", e)

        except Exception as e:
            print("Error:", e)
        return None
