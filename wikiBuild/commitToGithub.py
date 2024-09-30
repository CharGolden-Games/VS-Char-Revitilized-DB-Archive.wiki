from subprocess import *
from datetime import datetime

time = str(datetime.today().strftime('%d_%m_%Y-%H_%M_%S'))
filname = "logs/wikiBuild-" + time + ".log"

def getFilename():
    return filname

def pullFromGithub():
    try:
        print(check_output(['git', 'fetch']))
    except SubprocessError as e:
        print('Got an error!' + str(e))
        return
    try:
        print(check_output(['git', 'pull', '--commit']))
    except SubprocessError as e:
        print('Got an error!' + str(e))
        return

def pushToGithub(commitMsg:str):
    finalMsg = commitMsg
    if finalMsg == 'none':
        finalMsg = 'Commit from Python Script'
    try:
        print(check_output(['git', 'add', '*']))
    except SubprocessError as e:
        print('Got an error!' + str(e))
        return
    try:
        print(check_output(['git', 'commit', '-m', finalMsg]))
    except SubprocessError as e:
        print('Got an error!' + str(e))
        return
    try:
        print(check_output(['git', 'push', 'origin', 'master', '--porcelain']))
    except SubprocessError as e:
        print('Got an error!' + str(e))
        return
