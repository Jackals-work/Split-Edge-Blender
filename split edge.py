import bpy
import bmesh

obj = bpy.context.object

if obj is None or obj.type != 'MESH':
    raise Exception("اختر مجسم Mesh")

# الدخول لوضع Edit
bpy.ops.object.mode_set(mode='EDIT')

bm = bmesh.from_edit_mesh(obj.data)

# تأكد من تحديث التحديد
bm.edges.ensure_lookup_table()

# الحصول على الحواف المحددة
selected_edges = [e for e in bm.edges if e.select]

if not selected_edges:
    raise Exception("حدد Edge واحد على الأقل")

# تنفيذ Split (مثل زر Y)
bmesh.ops.split_edges(bm, edges=selected_edges)

# تحديث الميش
bmesh.update_edit_mesh(obj.data)

print("تم فصل جميع الحواف المحددة")
