import subprocess
import sys
from datetime import datetime

now_t = datetime.now().time()

resultf = subprocess.run(['/home/baa/Code/prayertime/pray', '-f'], capture_output=True, text=True, check=True)
fajrtime = resultf.stdout.strip()
fajr_t = datetime.strptime(fajrtime, "%I:%M %p").time()

resultz = subprocess.run(['/home/baa/Code/prayertime/pray', '-z'], capture_output=True, text=True, check=True)
zuhrtime = resultz.stdout.strip()
zuhr_t = datetime.strptime(zuhrtime, "%I:%M %p").time()

resulta = subprocess.run(['/home/baa/Code/prayertime/pray', '-a'], capture_output=True, text=True, check=True)
asrtime = resulta.stdout.strip()
asr_t = datetime.strptime(asrtime, "%I:%M %p").time()

resultm = subprocess.run(['/home/baa/Code/prayertime/pray', '-m'], capture_output=True, text=True, check=True)
maghribtime = resultm.stdout.strip()
maghrib_t = datetime.strptime(maghribtime, "%I:%M %p").time()

resulti = subprocess.run(['/home/baa/Code/prayertime/pray', '-i'], capture_output=True, text=True, check=True)
ishatime = resulti.stdout.strip()
isha_t = datetime.strptime(ishatime, "%I:%M %p").time()


# comaaaaaaaaands
fajr = f'echo "notify-send \'Time for prayer\'" | at {fajr_t}'
zuhr = f'echo "notify-send \'Time for prayer\'" | at {zuhr_t}'
asr = f'echo "notify-send \'Time for prayer\'" | at {asr_t}'
maghrib = f'echo "notify-send \'Time for prayer\'" | at {maghrib_t}'
isha = f'echo "notify-send \'Time for prayer\'" | at {isha_t}'




if(now_t < fajr_t):
    subprocess.run(fajr, shell=True)

if(now_t < zuhr_t):
    subprocess.run(zuhr, shell=True)

if(now_t < asr_t):
    subprocess.run(asr, shell=True)

if(now_t < maghrib_t):
     subprocess.run(maghrib, shell=True)

if(now_t < isha_t):
    subprocess.run(isha, shell=True)

sys.exit()






#-----------NOTE: this is not finished in the slightest i am still doing it1"
