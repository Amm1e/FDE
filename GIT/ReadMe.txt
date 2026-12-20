git init +> initializes git
git config --global user.name "Your Name" =>  give name to your PC
git config --global user.email "your.email@example.com" => give email for your PC
git config --list => gives all the configs of git 
git config --global --unset username.name => unsets the user.name

git status => gives the status of all the files in the git initialized folder
git add . or git add filename => adds all the file to the commit
git commit -m "message of commit" => take branch changes to staging environment
git branch -M main => chnags the branch name to main
git remote add origin "here is the main repository link where you want to push your code"
git remote -v => tells the vaule of branch to pusha dn fetch from in origin variable
git push -u origin main => push code to origina variable value form branch main(it could be named anything but main is what is standard)