import csv
 
input_file = "entrada.csv"
output_file = "saida_corrigida.csv"
 
EXPECTED_COLUMNS = 58
 
def clean_field(field):
    if field is None:
        return ""
    # remove quebras de linha internas
    field = field.replace("\n", " ").replace("\r", " ")
    # opcional: remove excesso de espaços
    field = " ".join(field.split())
    return field
 
with open(input_file, "r", encoding="utf-8", newline="") as infile, \
     open(output_file, "w", encoding="utf-8", newline="") as outfile:
 
    reader = csv.reader(infile, delimiter=",", quotechar='"')
    writer = csv.writer(outfile, delimiter=",", quotechar='"', quoting=csv.QUOTE_ALL)
 
    for i, row in enumerate(reader, start=1):
        # limpa campos
        row = [clean_field(col) for col in row]
 
        # valida quantidade de colunas
        if len(row) != EXPECTED_COLUMNS:
            print(f"[WARN] Linha {i} com {len(row)} colunas (esperado {EXPECTED_COLUMNS})")
           
            # ajuste automático
            if len(row) > EXPECTED_COLUMNS:
                row = row[:EXPECTED_COLUMNS]
            else:
                row += [""] * (EXPECTED_COLUMNS - len(row))
 
        writer.writerow(row)
