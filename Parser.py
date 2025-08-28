import re
from collections import Counter
import csv

def reader(filename):
    regexp = r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}'
    with open(filename, encoding='utf-8') as f:
        log = f.read()
        return re.findall(regexp, log)

def count(ips_list):
    return Counter(ips_list)

def write_csv(count):
    with open('output.csv', 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile, delimiter=';')

        writer.writerow(['IP', 'Frequency'])
        for ip, freq in count.items():
            writer.writerow([ip, freq])

if __name__ == '__main__':
    write_csv(count(reader('logs.log')))