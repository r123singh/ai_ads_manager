from runwayml import RunwayML
import time, base64

client = RunwayML()

image = 'animal.jpg'
with open(image, 'rb') as f:
    base64_image = base64.b64encode(f.read()).decode("utf-8")


task = client.image_to_video.create(
    model='gen3a_turbo',
    prompt_image=f"data:image/png;base64,{base64_image}",
    prompt_text='Generate a video',
)


task_id = task.id
print(task_id)

time.sleep(10)
task = client.tasks.retrieve(id=task_id)
while task.status not in ['SUCCEEDED', 'FAILED']:
    time.sleep(10)
    task = client.tasks.retrieve(id=task_id)

print('Task complete:',task)