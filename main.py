import tkinter as tk
from tkinter import ttk
import random
import threading
import time

# ----------------- Main Window -----------------
root = tk.Tk()
root.title("Sorting Algorithm Visualizer")
root.geometry("950x500")
root.config(bg='white')

# ----------------- Global Variables -----------------
array = []
rects = []
sorting = False
paused = False
reset_flag = False

# ----------------- Functions -----------------
def generate_array(size=50):
    global array, rects, sorting, reset_flag
    if sorting:
        return
    array = [random.randint(10, 400) for _ in range(size)]
    reset_flag = False
    draw_array_init(array)

def draw_array_init(array):
    """Create rectangles initially"""
    global rects
    canvas.delete("all")
    rects.clear()
    canvas_height = 400
    canvas_width = 800
    bar_width = canvas_width / len(array)
    for i, val in enumerate(array):
        x0 = i*bar_width
        y0 = canvas_height - val
        x1 = (i+1)*bar_width
        y1 = canvas_height
        rect = canvas.create_rectangle(x0, y0, x1, y1, fill='blue')
        rects.append(rect)
    canvas.update_idletasks()

def update_rects(colors=None):
    """Update rectangle heights/colors without deleting canvas"""
    canvas_height = 400
    canvas_width = 800
    bar_width = canvas_width / len(array)
    for i, val in enumerate(array):
        x0 = i*bar_width
        y0 = canvas_height - val
        x1 = (i+1)*bar_width
        y1 = canvas_height
        canvas.coords(rects[i], x0, y0, x1, y1)
        if colors:
            canvas.itemconfig(rects[i], fill=colors[i])
    canvas.update_idletasks()

def toggle_pause():
    global paused
    paused = not paused
    btn_pause.config(text="Resume" if paused else "Pause")

def reset_array():
    global reset_flag, sorting
    reset_flag = True
    sorting = False
    generate_array()
    btn_pause.config(text="Pause")

def get_speed():
    return max(0.001, (200 - speed_slider.get()) / 1000)

# ----------------- Sorting Algorithms -----------------
def bubble_sort():
    global array, sorting, paused, reset_flag
    sorting = True
    n = len(array)
    for i in range(n):
        for j in range(n-i-1):
            if reset_flag: sorting=False; return
            while paused: time.sleep(0.05)
            if array[j] > array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
            colors = ['red' if x==j or x==j+1 else 'blue' for x in range(n)]
            update_rects(colors)
            time.sleep(get_speed())
    update_rects(['green']*n)
    sorting = False

def insertion_sort():
    global array, sorting, paused, reset_flag
    sorting = True
    n = len(array)
    for i in range(1,n):
        key = array[i]
        j = i-1
        while j>=0 and array[j]>key:
            if reset_flag: sorting=False; return
            while paused: time.sleep(0.05)
            array[j+1]=array[j]
            colors = ['red' if x==j or x==j+1 else 'blue' for x in range(n)]
            update_rects(colors)
            time.sleep(get_speed())
            j-=1
        array[j+1]=key
        colors = ['green' if x<=i else 'blue' for x in range(n)]
        update_rects(colors)
        time.sleep(get_speed())
    update_rects(['green']*n)
    sorting=False

def selection_sort():
    global array, sorting, paused, reset_flag
    sorting = True
    n = len(array)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if reset_flag: sorting=False; return
            while paused: time.sleep(0.05)
            if array[j]<array[min_idx]: min_idx=j
            colors = ['red' if x == j or x==min_idx else 'blue' for x in range(n)]
            update_rects(colors)
            time.sleep(get_speed())
        array[i], array[min_idx]=array[min_idx], array[i]
        colors = ['green' if x<=i else 'blue' for x in range(n)]
        update_rects(colors)
        time.sleep(get_speed())
    update_rects(['green']*n)
    sorting=False

# ----------------- MergeSort -----------------
def merge_sort_thread():
    global sorting
    sorting=True
    _merge_sort(0,len(array)-1)
    if not reset_flag:
        update_rects(['green']*len(array))
    sorting=False

def _merge_sort(start,end):
    global array, paused, reset_flag
    if start>=end or reset_flag: return
    mid=(start+end)//2
    _merge_sort(start,mid)
    _merge_sort(mid+1,end)
    # merge
    temp=[]
    i,j=start,mid+1
    while i<=mid and j<=end:
        while paused: time.sleep(0.05)
        if reset_flag: return
        if array[i]<array[j]: temp.append(array[i]); i+=1
        else: temp.append(array[j]); j+=1
    while i<=mid: temp.append(array[i]); i+=1
    while j<=end: temp.append(array[j]); j+=1
    for k in range(len(temp)):
        array[start+k]=temp[k]
        colors=['green' if start<=x<=end else 'blue' for x in range(len(array))]
        update_rects(colors)
        time.sleep(get_speed())

# ----------------- QuickSort -----------------
def quick_sort_thread():
    global sorting
    sorting=True
    _quick_sort(0,len(array)-1)
    if not reset_flag:
        update_rects(['green']*len(array))
    sorting=False

def _quick_sort(start,end):
    global array, paused, reset_flag
    if start>=end or reset_flag: return
    pivot=array[end]
    i=start-1
    for j in range(start,end):
        while paused: time.sleep(0.05)
        if reset_flag: return
        if array[j]<=pivot:
            i+=1
            array[i],array[j]=array[j],array[i]
        colors=['red' if x==j or x==end else 'blue' for x in range(len(array))]
        update_rects(colors)
        time.sleep(get_speed())
    array[i+1],array[end]=array[end],array[i+1]
    colors=['green' if start<=x<=end else 'blue' for x in range(len(array))]
    update_rects(colors)
    _quick_sort(start,i)
    _quick_sort(i+2,end)

# ----------------- Thread Helper -----------------
def start_sorting_thread(func):
    global sorting
    if not sorting:
        threading.Thread(target=func,daemon=True).start()

# ----------------- GUI -----------------
canvas=tk.Canvas(root,width=800,height=400,bg='white')
canvas.pack(pady=20)

controls_frame=tk.Frame(root,bg='white')
controls_frame.pack(pady=10)

btn_generate=tk.Button(controls_frame,text="Generate Array",command=generate_array,bg='lightblue')
btn_generate.grid(row=0,column=0,padx=10)

btn_bubble=tk.Button(controls_frame,text="Bubble Sort",command=lambda:start_sorting_thread(bubble_sort),bg='lightgreen')
btn_bubble.grid(row=0,column=1,padx=10)

btn_insertion=tk.Button(controls_frame,text="Insertion Sort",command=lambda:start_sorting_thread(insertion_sort),bg='lightgreen')
btn_insertion.grid(row=0,column=2,padx=10)

btn_selection=tk.Button(controls_frame,text="Selection Sort",command=lambda:start_sorting_thread(selection_sort),bg='lightgreen')
btn_selection.grid(row=0,column=3,padx=10)

btn_merge=tk.Button(controls_frame,text="Merge Sort",command=lambda:start_sorting_thread(merge_sort_thread),bg='lightgreen')
btn_merge.grid(row=0,column=4,padx=10)

btn_quick=tk.Button(controls_frame,text="Quick Sort",command=lambda:start_sorting_thread(quick_sort_thread),bg='lightgreen')
btn_quick.grid(row=0,column=5,padx=10)

btn_pause=tk.Button(controls_frame,text="Pause",command=toggle_pause,bg='orange')
btn_pause.grid(row=0,column=6,padx=10)

btn_reset=tk.Button(controls_frame,text="Reset",command=reset_array,bg='red')
btn_reset.grid(row=0,column=7,padx=10)

speed_slider=ttk.Scale(controls_frame,from_=1,to=200,orient=tk.HORIZONTAL,length=200)
speed_slider.set(50)
speed_slider.grid(row=0,column=8,padx=10)
speed_label=tk.Label(controls_frame,text="Speed",bg='white')
speed_label.grid(row=0,column=9)

generate_array()
root.mainloop()
