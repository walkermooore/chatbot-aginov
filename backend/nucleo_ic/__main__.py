"""Demonstração local: python -m nucleo_ic --faq ../data/FAQ.csv"""
import argparse
from datetime import date
import json

from .service import process_file

def main():
    parser = argparse.ArgumentParser(description="Demonstração experimental AGINOV")
    parser.add_argument("--faq", required=True, help="Caminho para a base CSV")
    args = parser.parse_args()
    print("Protótipo local. Não envie dados pessoais. Não substitui atendimento oficial.")
    while True:
        try:
            question = input("Pergunta (vazio para sair): ")
        except (EOFError, KeyboardInterrupt):
            break
        if not question.strip():
            break
        result = process_file(question, args.faq, today=date.today())
        print(json.dumps(result.public(), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
