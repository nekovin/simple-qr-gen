# QR-Codes

## EXE
qr-generator.exe

## Requirements
Make sure the exe file exists,
The data/ folder is next to it,
data/input folder and data/qr-codes folder exists,
data/input/input.xlsx exists and has 2 columns: link and qr-code exactly. 

## Usage.
Paste your links under the links column, then run the exe. 

input.xlsx
link	                    qr-code
https://github.com/nekovin	
https://www.google.com/search	


Afterwards, input_with_qr_codes.xlsx will get made with paths to each qr code and the pngs will be saved under data/qr-codes.

input_with_qr_codes.xlsx
link	                    qr-code
https://github.com/nekovin	...\qr-generator-windows\data\qr-codes\nekovin.png
https://www.google.com/search	...\qr-generator-windows\data\qr-codes\search.png
