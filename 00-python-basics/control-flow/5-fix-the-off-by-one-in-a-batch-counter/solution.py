def num_batches(n_items, batch_size):
    counter = 0
    while n_items > 0:
        n_items -= batch_size
        counter += 1

    return counter
