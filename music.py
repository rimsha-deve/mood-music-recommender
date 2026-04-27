import numpy as np
import webbrowser
import time 
energetic=np.array(["sayian superstar","jugni will yoiu mary me","breakup song","chitiyan kalayian","nachan gy sari raat"])
energetic_links=np.array(["https://youtu.be/R6iovtWNKo4?si=ZTZhRuURQ8KyGBbu","https://youtu.be/QCt_AWTmFwc?si=y1hqmmBBLR5mKxSy","https://youtu.be/kd5KqlmcHNo?si=aOA7yKT-jn44mFYj","https://youtu.be/zpsVpnvFfZQ?si=ctpLDiXUANHFLHh8","https://youtu.be/rxMmistOjCA?si=aFy3bmLADDHMyJYb"])

chill=np.array(["calm down","love me like you do","good soldier","shaamat song","unstopabble"])
chill_links=np.array(["https://youtu.be/WcIcVapfqXw?si=IunAfOAUcgxgVBg6","https://youtu.be/uWoYIOcOpwU?si=VsPkNJKjlgXJrTMx","https://youtu.be/czWcyZRAMtk?si=SAQnjsNg-S1GqJWj","https://youtu.be/l4BSJZnEX_c?si=fc90qwundP-7wsQg","https://youtu.be/jJvDnYdD8JQ?si=hRIOFPMzt3207Dqo"])

sad=np.array(["qurbaniya" ,"hassad","oh sahib","kaash","peera ve peera"])
sad_link=np.array(["https://youtu.be/CHQPZxlWXYU?si=GHP4ebfjY0q5afA-","https://youtu.be/zS9_S-kxoqk?si=UUvUjm0LZAQfnGKe","https://youtu.be/2AbBhSYc58I?si=o04yMNXonevcu564","https://youtu.be/aUKXa1u0VYk?si=0UiRkHmGMQNEvh24","https://youtu.be/1CIPlfSThd0?si=Sed7sWjXHdQL-qwm"])
happy=np.array(["tich button","aao raja ","butterfly","love you zindagi","miley cyrus flowers"])
happy_link=np.array(["https://youtu.be/h8L2JfZuIxE?si=iKVKcQzRaB5BLR0Y","https://youtu.be/66VN2ZIWPnw?si=E1mWlkFuZSVQIrIB","https://youtu.be/8LCEc_xPANw?si=nKmOw_ai3w4F2N6B","https://youtu.be/bw7bVpI5VcM?si=SW8jlgH-O1Y_gFPD","https://youtu.be/fQemUin8g-I?si=FW9IAU7WNg4I84cF"])
mood_history = []
used_energetic = []
used_chill = []
used_sad = []
used_happy = []
while True:

 mood=input("Enter your mood? ").lower().strip()
 if mood=="exit":
  print("Thank you for using Mood Music Recommender!")
  print("🎵================================🎵")
  print("       your Mood History!       ")
  print("🎵================================🎵")
  print(mood_history)
  mood_array=np.array(mood_history)
  energetic_count=np.sum(mood_array=="energetic")
  chill_count=np.sum(mood_array=="chill")
  sad_count=np.sum(mood_array=="sad")
  happy_count=np.sum(mood_array=="happy")
  print(f"😄 Happy    : {happy_count} times")
  print(f"😢 Sad      : {sad_count} times")
  print(f"⚡ Energetic: {energetic_count} times")
  print(f"😎 Chill    : {chill_count} times")
  print("🎵================================🎵")

  counts={"energetic":energetic_count,"chill":chill_count,"sad":sad_count,"happy":happy_count}
  most=max(counts,key=counts.get)
  print(f"🏆 most of the time: {most}!")

  break
 
 else:
  if mood=="energetic":
   if len(used_energetic)==len(energetic):
     used_energetic.clear()
   remaning=[i for i in range(len(energetic)) 
                 if i not in used_energetic]
   print("Time to get energetic! Here's your track 🎵")
   i = np.random.choice(remaning)
   used_energetic.append(i)
   print(energetic[i])
   time.sleep(1)
   webbrowser.open(energetic_links[i])
  elif mood=="chill":
   if len(used_chill)==len(chill):
    used_chill.clear()
   remaning=[b for b in range(len(chill))
                   if b not in used_chill]
   print("Sit back and relax 🎵")
   b=np.random.choice(remaning)
   used_chill.append(b)
   print(chill[b])
   time.sleep(1)
   webbrowser.open(chill_links[b])
  elif mood=="sad":
   if len(used_sad)==len(sad):
    used_sad.clear()
   remaning=[c for c in range(len(sad))
                  if c not in used_sad]
   print("Here's something to soothe your mood 🎵")
   c=np.random.choice(remaning)
   used_sad.append(c)
   print(sad[c])
   time.sleep(1)
   webbrowser.open(sad_link[c])

  elif mood=="happy":
    if len(happy)==len(used_happy):
     used_happy.clear()
    remaning=[d for d in range(len(happy))
                if d not in used_happy]
    print("Spreading good vibes! 🎵")
    d=np.random.choice(remaning)
    used_happy.append(d)
    print(happy[d])
    time.sleep(1)
    webbrowser.open(happy_link[d])

  else:
   print("Invalid mood. Please enter: energetic/chill/sad/happy")
  if mood in ["energetic","chill","sad","happy"] :
   mood_history.append(mood)