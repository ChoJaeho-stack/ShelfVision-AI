"""Union measurements in non-negative image coordinates."""
def width_union(intervals):
    length=end=0
    for a,b in sorted(intervals):
        length+=max(0,b-max(end,a))
        end=max(end,b)
    return length


def union_area(rects):
    edges=sorted(set(x for r in rects for x in (r[0],r[2])))
    return sum((b-a)*width_union([(y,v) for x,y,u,v in rects if x<b and u>a])
               for a,b in zip(edges,edges[1:]))


def clip(a,b):
    x,y,u,v=max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),min(a[3],b[3])
    return (x,y,u,v) if u>x and v>y else None


def area(r):
    return (r[2]-r[0])*(r[3]-r[1])


