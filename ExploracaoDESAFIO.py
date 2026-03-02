def explorarPlaneta():
    conquistas = 0
    explorando = True

    print("=" * 40)
    print("A nave Exploradora Estelar chegou em Alphara-7." \
    "\nPegue o seu traje espacial avançado e avance na sua jornada!")
    print("A tripulação inicia a exploração.")
    print("=" * 40)

    while explorando:
        obstaculo = input("Existe uma montanha no caminho? (s/n):").lower()

        if obstaculo == "s":
            escolha = input("Deseja (escalar) ou (contornar)? ").lower()
            if escolha == "escalar":
                escalando = input("Conseguiu escalar? (s/n):").lower()

                if escalando == "s":
                    print("Parabéns! Montanha escalada com sucesso!\n")
                    conquistas += 1
                else:
                    print("Falha na escalada. Tente novamente\n")
                    continue
    
            elif escolha == "contornar":
                print("Parabéns! A montanha foi contornada com sucesso!\n")
                conquistas += 1

        descoberta = input("Encontrou minerais raros ou sinais de vida? (s/n):").lower()

        if descoberta == "s":
            print("Dados científicos coletados com sucesso!\n")
            conquistas += 1

            decisao = input("Desejam continuar explorando? (s/n):").lower()
            
            if decisao == "n":
                explorando = False

        else:
            print("Nada encontrado. Continuando exploração\n")

    print("=" * 40)
    print("\nA tripulação retorna à nave que vai em direção à Terra novamente!")
    print("Total de conquistas adquiridas ",conquistas)
    print("Missão finalizada com sucesso\n")
    print("=" * 40)

explorarPlaneta()