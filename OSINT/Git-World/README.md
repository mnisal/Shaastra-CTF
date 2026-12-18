# Git World

## Category
OSINT

## Challenge Description
Can you navigate the twists and turns of the file and find the flag?

Download the attached repository and dig through its history. git log shows more commits than the latest file content lets on — and there's more than one branch.

Flag format: Shaastra{...}

## Methodology
1. first look

after downloading and extracting the repository, i opened the gitquestion folder and checked the files, there was basically just a msg.txt saying to keep searching for the flag lol, so clearly the latest file content wasnt giving the full story and i had to dig into the git history instead

checking all branches

first i checked the commit history along with all available branches using

git log --all --oneline --graph --decorate

this showed that there were multiple commits on master and also another branch called side, which i wasnt currently on, so checking only the current branch would have made me miss some stuff

2. digging through old commits

next i checked the actual changes made in every commit using

git log --all -p

while going through the diffs i found that one of the older commits had added Here is the flag for you: Shaastra{m@ to msg.txt, but a later commit deleted that line, so it was hidden in the history even though it wasnt present in the latest file anymore, got the first part

i also noticed a commit mentioning that it would help find the second part of the flag, but there was nothing useful in its file changes, kinda sus ngl

3. checking commit details

since the previous commit was pointing towards the second part, i decided to check the commit metadata as well instead of only looking at file changes

git log --all --format='%h | %an <%ae> | %s'

most commits had normal author names like user1 and user2, but one commit had the author name ster_!n, which turned out to be the second part of the flag, apparently even commit metadata can hide things lol

4. finding the other branch

finally i checked the side branch and found a file called flag.txt which contained

And here is the last part: _g1t_commit}

that gave me the final missing piece, i also checked git fsck and looked through reflog, tags and stash but didnt find anything else useful

5. putting everything together

now it was just a matter of joining the three parts in the correct order

first part: Shaastra{m@

second part: ster_!n

third part: _g1t_commit}

combining them gave the final flag

flag - Shaastra{m@ster_!n_g1t_commit}



