# Git Learn By Doing Level 10

Save a city from a nuclear strike

## TASK

1. Unzip the `code.zip` to the root directory
2. Repair the code by finding which git stash contains the missing code
3. Get the nuclear launch code by running the `generator.py` 
4. Stop the launch by running the `stop_launch.py` with the launch code obtained from the previous step.
## Story

There are 2 scientists , Dr. Grace Vanderwaal , and Dr. Neil Oblivion working on a top secret project. They spend hours developing the program and what the program does is that , you can specify a location and there is a rocket launcher which will launch a rocket to that location. But there are some things needed for it to work.

1. The launch code which is an alphanumeric code.
2. The coordinates of the location where the rocket has to be launched.

They can also change the trajectory of the rocket mid air. But it also requires the launch code.

---

Initially Dr. Vanderwaal was the head of the project, but one day she accidentally committed a `.app.log` file containing the other scientist's credentials and details. So the head of the project was furious and he removed Dr. Vanderwaal from the project and made Dr. Oblivion the head of the project. 

---

One day , they are told to deploy the rockets to a specified place , Oblivion set the coordinates and Major Shinderu generated the launch code and entered it. And he left to drink some water. Suddenly their base got attacked by the neighbouring country. Dr. Oblivion is a very talented scientist, but she has a small problem—she gets anxious and forgets small things easily. So she created a program to generate the launch code, so when the Major Shinderu (Head of the unit) logs in with his credentials, he will get a launch code generated for him. Dr. Oblivion was uploading the code to git, when she suddenly got a call from the Major, saying

"Our location has been compromised, so hide the program"

So Dr. Oblivion thought , what if instead of deleting the code, she could hide it or corrupt it. She hides the library which generates the launch code and corrupts it. The library was initially working but she coded some bugs on top of the working code, but stashed the working part before the merge so , the stashed part is not in the cloud either. 

---

The opposing country overwhelmed the base and captured all the soldiers.
And in the attack, Major Shinderu drank a poison and killed himself. And when the neighbouring country visited the base , there was no Major. Dr. Oblivion told the neighbouring country's Major (Major Hazel Grace) that 

- "Major Shinderu is dead and he is the only one who has the access to the launch code, we need his credentials to generate the launch code" 

- "I don't care what you do , stop the rocket from hitting our city" - said Major Hazel Grace


- "Oblivion has access to the launch code" - Shouted one of the scientist 

The scientist was a spy from the neighbouring country.

Dr. Oblivion panicked and got anxious, she forgot her credentials and her body started shaking.


- "Do you remember your credentials ?" - Asked Major Hazel Grace
- "I...I...I...I don't remember" - Stuttered Dr. Oblivion
- "Bam !!" - Sound of a gunshot


Dr. Oblivion fell to the ground, Dr. Vandewaal was passing by and  saw Dr. Oblivion getting shot and she also lost her consciousness , and fell to the ground.

- "I did only fire the other scientist , how come both of them are down ?" - Asked Major Hazel Grace

- "And where did the other scientist came from ?" - Asked Major Hazel Grace

- "Wake her up and get the launch code" - Ordered one of his soldiers

You are the agent , you need to find the launch code and stop the rocket from hitting your city or you are the next one that get shot.


## Theory

### Git Stash
Git stash is a useful tool , which allows your uncommitted changes to be saved temporarily and you can reapply them later on.
eg: 


```python
print("Hello World")
+ print("This is a new line added")
```
if the `print("This is a new line added")` is not committed and you want to switch to another branch, you can use git stash to save the changes temporarily.

```bash
git stash
```
after you run the command 
```python
print("Hello World")
```
You can see that the new line is removed and you can see the stashed changes by running 
```bash
git stash list
```
You can reapply the stashed changes by running
```bash
git stash apply stash@{0} #0 is the index of the stash
```
and the file will look like this
```python
print("Hello World")
print("This is a new line added")
```


---


eg:
![alt text](images/image.png)

You can see that there are 2 stashes, you can apply the stash by running 
```bash
git stash apply stash@{1}
```
