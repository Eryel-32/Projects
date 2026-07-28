def hanoi_solver(n):
    source = list(range(n, 0, -1))
    auxiliary = []
    target = []

    states = []
    states.append(f"{source} {auxiliary} {target}")

    def move(disks, src, aux, dst):
        if disks == 1:
            dst.append(src.pop())
            states.append(f"{source} {auxiliary} {target}")
            return

        move(disks - 1, src, dst, aux)

        dst.append(src.pop())
        states.append(f"{source} {auxiliary} {target}")

        move(disks - 1, aux, src, dst)

    if n > 0:
        move(n, source, auxiliary, target)

    return "\n".join(states)