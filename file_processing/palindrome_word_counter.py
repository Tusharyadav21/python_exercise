def countpalindrome(sentence):
    count = 0
    flag = True
    sentence = sentence.upper()
    word = sentence.split()
    for i in range(len(word)):
        length = len(word[i])
        if length == 1:
            flag = True
        else:
            for j in range(int(length / 2)):
                if word[i][j] != word[i][length - j - 1]:
                    flag = False
                    break
                else:
                    flag = True

        if flag == True:
            count += 1
    print(count)


sentence = str(input())
countpalindrome(sentence)
