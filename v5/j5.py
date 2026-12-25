"""shared by several stories: cut land at the edge of a map table"""
import bmesh


def clip(obs, hx, hy):
    for o in obs:
        if o.type != "MESH":
            continue
        bm = bmesh.new()
        bm.from_mesh(o.data)
        for co, no in (((hx, 0, 0), (1, 0, 0)), ((-hx, 0, 0), (-1, 0, 0)), ((0, hy, 0), (0, 1, 0)), ((0, -hy, 0), (0, -1, 0))):
            g = bm.verts[:] + bm.edges[:] + bm.faces[:]
            q = bmesh.ops.bisect_plane(bm, geom=g, plane_co=co, plane_no=no, clear_outer=True)
            ed = [x for x in q["geom_cut"] if isinstance(x, bmesh.types.BMEdge)]
            if ed:
                bmesh.ops.holes_fill(bm, edges=ed, sides=0)
        bm.to_mesh(o.data)
        bm.free()
