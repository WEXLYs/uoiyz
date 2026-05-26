import vk_api
import random 
from vk_api.longpoll import VkLongPoll, VkEventType
TOKEN = "vk1.a.XyO8KCnoYvoksge8x9J1j85-gETS166a9RnbHLaQMXpvxDumNTaKZ1f5mY59lrivIzHqtbvWSjhFLZpzUuigkbtXFkYHDwspDpck-72HjZtDX0R5BFpV-sTNkIUYj9fvHj_eSoBUn_R-u2zQYoIFBLFzz3C5OFnxVM5dwRrof3Io09nDWgAB7OFYmXO5jy5sgBYkEvsI-J-gkZa4rHha-g"
vk_session = vk_api.VkApi(token=TOKEN)
longpool = VkLongPoll(vk_session)
vk = vk_session.get_api()
for event in longpool.listen():
    if event.type == VkEventType.MESSAGE_NEW and event.to_me and event.text:
        if event.from_user:
            answer = event.text
            if answer == "potyu":
                vk.messages.send(user_id = event.user_id,message = answer,random_id=random.randint(1,10000000))
