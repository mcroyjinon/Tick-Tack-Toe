from ticktacktoe import TickTackToe


if __name__ == '__main__':
    while True:
        prompt: str = input('What would you like to do?\n1: Play a game\n2: View a game\n' + 'Exit\n')

        match prompt:
            case '2':
                pass
            case 'Exit':
                exit(0)
            case '1':
                print('\n------------------')

                name = input('\nWhat would you like the game name to be? ')

                print('\n------------------')

                game = TickTackToe(name)

                print("\nO's Turn")