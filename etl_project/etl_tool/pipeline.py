from etl_tool.extract import  read_from_csv
from etl_tool.transform import transform
from etl_tool.load import  write_to_csv

def run_pipeline (input_file, output_file):
     
     data =  read_from_csv(input_file)

     transformed = transform(data)

     write_to_csv = (transformed,output_file )
