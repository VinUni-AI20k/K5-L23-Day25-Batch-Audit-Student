"""Find tilted cuboids (roll/pitch != 0) in one CVAT job and stand them upright.

    python src/fix_tilt.py --host http://localhost:8080 --user TAI_KHOAN --job 48
    python src/fix_tilt.py --host http://localhost:8080 --user TAI_KHOAN --job 48 --apply

`quality_3d.py fetch-job` stops on a cuboid that was rotated in a side view in CVAT ("cuboid
nghiêng (roll/pitch khác 0)"), because lot files only hold upright boxes (x, y, z, l, w, h, yaw).
Without --apply this only lists the tilted cuboids. With --apply it sets roll and pitch to 0 in
CVAT and keeps everything else: centre, size, yaw, label, attributes (pp_id, ...), occluded.
--shape limits the change to the listed shape ids. Save the job in CVAT before running, and
reload the job page after --apply. The password comes from CVAT_PASSWORD or a prompt.
"""

import argparse
import getpass
import math
import os
from pathlib import Path
import sys

TOL = 1e-6  # same tolerance as quality_3d.py fetch-job


def tilted(shape):
    return (shape.type.value == "cuboid" and len(shape.points) >= 6
            and (abs(shape.points[3]) > TOL or abs(shape.points[4]) > TOL))


def describe(shape, frames, labels):
    x, y, z, roll, pitch, yaw, length, width, height = shape.points[:9]
    label = labels.get(shape.label_id)
    spec = {a.id: a.name for a in (getattr(label, "attributes", None) or [])}
    attrs = {spec.get(a.spec_id): a.value for a in (getattr(shape, "attributes", None) or [])}
    frame = frames[shape.frame] if 0 <= shape.frame < len(frames) else f"#{shape.frame}"
    return (f"shape {shape.id} · frame {frame} · {label.name if label else shape.label_id} · "
            f"pp_id={attrs.get('pp_id') or '-'} · roll {math.degrees(roll):+.1f}° pitch {math.degrees(pitch):+.1f}° · "
            f"tâm ({x:.2f}, {y:.2f}, {z:.2f}) · {length:.2f}×{width:.2f}×{height:.2f} m · "
            f"yaw {math.degrees(yaw % math.tau):.1f}°")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--host", required=True)
    parser.add_argument("--user", required=True)
    parser.add_argument("--job", type=int, required=True)
    parser.add_argument("--shape", type=int, nargs="+", help="chỉ sửa các shape id này")
    parser.add_argument("--apply", action="store_true", help="ghi roll = pitch = 0 vào CVAT (mặc định chỉ liệt kê)")
    args = parser.parse_args()

    from cvat_sdk import make_client, models
    from cvat_sdk.api_client.exceptions import ApiException
    from cvat_sdk.core.proxies.annotations import AnnotationUpdateAction

    secret = os.environ.get("CVAT_PASSWORD") or getpass.getpass("Mật khẩu CVAT: ")
    try:
        client = make_client(args.host, credentials=(args.user, secret))
    except ApiException as exc:
        if exc.status in (400, 401):
            parser.exit(2, f"CVAT từ chối đăng nhập '{args.user}': sai tên hoặc mật khẩu "
                           "(tắt bộ gõ tiếng Việt khi nhập mật khẩu).\n")
        raise
    with client:
        job = client.jobs.retrieve(args.job)
        task = client.tasks.retrieve(job.task_id)
        frames = [Path(f.name).stem.removesuffix("_pcd") for f in task.get_meta().frames]
        labels = {label.id: label for label in task.get_labels()}

        shapes = [s for s in job.get_annotations().shapes if tilted(s)]
        if args.shape:
            missing = set(args.shape) - {s.id for s in shapes}
            if missing:
                parser.exit(2, f"không thấy cuboid nghiêng với id: {', '.join(map(str, sorted(missing)))}\n")
            shapes = [s for s in shapes if s.id in set(args.shape)]
        if not shapes:
            print(f"job {args.job}: không có cuboid nghiêng.")
            return
        print(f"job {args.job}: {len(shapes)} cuboid nghiêng")
        for shape in shapes:
            print("  " + describe(shape, frames, labels))
        if not args.apply:
            print("Chưa sửa gì. Chạy lại với --apply để đặt roll = pitch = 0.")
            return

        fixed = []
        for shape in shapes:
            data = shape.to_dict()
            points = list(data["points"])
            points[3] = points[4] = 0.0
            data["points"] = points
            fixed.append(models.LabeledShapeRequest(**data))
        job.update_annotations(models.PatchedLabeledDataRequest(shapes=fixed), action=AnnotationUpdateAction.UPDATE)

        left = [s.id for s in job.get_annotations().shapes if tilted(s) and s.id in {f.id for f in fixed}]
        if left:
            parser.exit(1, f"CVAT vẫn còn nghiêng: {', '.join(map(str, left))}\n")
        print(f"Đã đặt roll = pitch = 0 cho {len(fixed)} cuboid. Tải lại trang job trong CVAT rồi chạy lại fetch-job.")


if __name__ == "__main__":
    main()
