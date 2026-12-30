def stream_labels(n):
    arr = n*['None']
    for i in range(0, n):
        if (i+1) % 3 == 0 and (i+1) % 5 == 0:
            arr[i] = 'chunk-flush'
        elif (i+1) % 3 == 0:
            arr[i] = 'chunk'
        elif (i+1) % 5 == 0:
            arr[i] = 'flush'
        else:
            arr[i] = str(i+1)
    return arr
