from subprocess import *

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

def pushToGithub():
    try:
        print(check_output(['git', 'add', '*']))
    except SubprocessError as e:
        print('Got an error!' + str(e))
        return
    try:
        print(check_output(['git', 'commit', '-m', 'Commit from Python Script']))
    except SubprocessError as e:
        print('Got an error!' + str(e))
        return
    try:
        print(check_output(['git', 'push', 'origin', 'master', '--porcelain']))
    except SubprocessError as e:
        print('Got an error!' + str(e))
        return
