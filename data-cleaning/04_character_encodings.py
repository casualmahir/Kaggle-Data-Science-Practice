# Kaggle Learn: Data Cleaning - Lesson 4: Character Encodings

# Q1: Convert bytes from one encoding to another by decoding to text first,
# then encoding to bytes again.
sample_entry = b'\xa7A\xa6n'
new_entry = sample_entry.decode('big5-tw').encode('utf-8')

# Q2: Look at the first bytes of the file to guess its encoding.
with open("../input/fatal-police-shootings-in-the-us/PoliceKillingsUS.csv", 'rb') as rawdata:
    result = charset_normalizer.detect(rawdata.read(10000))
print(result)

# Read the file with the encoding that works.
police_killings = pd.read_csv(
    "../input/fatal-police-shootings-in-the-us/PoliceKillingsUS.csv",
    encoding="Windows-1252"
)

# Q3: Save the cleaned DataFrame as a UTF-8 CSV file.
police_killings.to_csv("PoliceKillingsUS_utf8.csv", encoding='utf-8')
