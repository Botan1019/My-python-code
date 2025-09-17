#Quiz questions and answers

quiz_data = [
#Yes/No questions
{'question': 'Q1! China is the nearest location to Japan.(yes/no):', 'answer': 'no'},
{'question': 'Q2! The Japanese flag just uses two colour. (yes/no):', 'answer': 'yes'},
{'question': 'Q3! Tokyo is the capital city of Japan. (yes/no):', 'answer': 'yes'},
{'question': 'Q4! The highest temperature in Japan is over 40℃. (yes/no):', 'answer': 'yes'},
{'question': 'Q5! Japan is located in the west of the Eurasian continent. (yes/no): ', 'answer': 'no'},

#Select questions
{'question': 'Q6! How much is the population of Tokyo? (a.1,800,000・b.2,600,000・c.14,000,000):','answer': 'c'},
{'question': 'Q7! How tall is the Tokyo Sky Tree? (a.333m・b.634m・c.780m):','answer': 'b',},
{'question': 'Q8! Which is the longest school holiday? (a.Summer Holiday ,b.Winter Holiday,c.All holiday have the same number of days):','answer': 'a'},
{'question': "Q9! At what age can you get a driver's license in Japan? (a.16 years old ,b.18 years old ,c.20 years old ):", 'answer': 'b'},
{'question': "Q10! What is Japan's national bird? (a.Crane, b.Peregrine Falcon, c.Pheasant):", 'answer': 'c'},
{'question': "Q11! What sport is considered Japan's national sport? (a.Judo, b.Kendo c.Sumo):", 'answer': 'c'},
{'question': 'Q12! What is the altitude of Mount Fuji? (a.3,776m, b.2350m, c.4,012m):', 'answer': 'a'},
{'question': 'Q13! How many island does Japan have? (a.6852 ,b.89 ,c.736 ):','answer': 'a'},
{'question': 'Q14! What is the current period of Japan? (a.The Heisei period,b.The Reiwa period c.The Syouwa period):','answer': 'b'},
{'question': 'Q15! How long a history does Japan have? (a.1067 ,b.1965 ,c.2685 ):','answer': 'c'}
]

def run_quiz():
    print('Welcome to the quiz! This quiz is about Japan. ')
    print('There questions 1 to 5 could answer by Yes or No and the questions 6 to 15 could answer from the choices')
    print('When you finish this quiz, you will have the option to reset your score and try again or quit.')
    print('Good luck!\n')

    score = 0
    correct_answers = []
    incorrect_answers = []

    print("Let's start the quiz! Answer the following questions:")

    #Loop through each question
    for item in quiz_data:
        question = item['question']
        correct_answer = item['answer']
        user_answer = input(question).strip().lower()

    #check if the answer is correct
        if user_answer.strip().lower() == correct_answer.lower():
            print('Correct!\n')
            score += 1
            correct_answers.append(question)
        elif print(f"Wrong! the correct answer is {correct_answer}.\n"):
             incorrect_answers.append(question)
        else:
            print('Invalid answer! Could you answer in line with the questions?')

#Display the final score
    print(f'The quiz has finished! Your total score is: {score} out of {len(quiz_data)}')

#Final performance evaluation based on score
    if score == len(quiz_data):
        print('Excellent! You got all correct!')
    elif 10 <= score < 15:
        print('Good work!')
    else:
        print('You can do better next time!')

#Display correct answers using a for loop
    if correct_answers:
        print('\nYou got these questions correct:')
        for correct in correct_answers:
            print(f'- {correct}')

#Diaplay incorrect answers using a for loop
    if incorrect_answers:
        print('\nYou missed these questions:')
        for incorrect in incorrect_answers:
            print(f'- {incorrect}')

#Button-like functionality at the end
while True:
    run_quiz()
    print('\nWhat would you like to do next?')
    print('1. Restart(play again with the same questions)')
    print('2. Quit')

    user_choice = input('Enter 1 or 2: ')
    if user_choice == '1':
       print("\nScore has been reset. Let's start again!\n")

    elif user_choice == '2':
       print('Thank you for playing! Goodbye!')
       exit()
    else:
       print('Invalid choice. Please try again.')
