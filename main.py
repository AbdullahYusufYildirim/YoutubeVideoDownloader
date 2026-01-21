from pytubefix import YouTube

url = input("please enter the video url what video do you want :")

path = input("Please enter the file path where you want to save the video")

yt = YouTube(url)


video = yt.streams.get_highest_resolution()

video.download(output_path=path)
