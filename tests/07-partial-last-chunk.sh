#!/bin/bash
set -o errexit
set -o pipefail

[ -z "$VG" ] && exit 10

# pool chunks twice the extent size, volumes 1.5 chunks long, so the last
# chunk of each volume extends beyond the end of the volume
extent=$(vgs --noheadings --units b --nosuffix -o vg_extent_size $VG | tr -d ' ')
chunk=$((2 * extent))

lvcreate --type thin-pool -L $((4 * chunk))b --chunksize ${chunk}b --thinpool tpool_src $VG
lvcreate --type thin -V $((3 * extent))b --thinpool tpool_src -n tlv_source $VG
lvcreate --type thin -V $((3 * extent))b --thinpool tpool_src -n tlv_target $VG

# map the last, partial chunk
dd if=/dev/urandom of=/dev/$VG/tlv_source bs=4k count=1 seek=$((chunk / 4096)) oflag=direct

lvcreate --snapshot /dev/$VG/tlv_source -n snap_source0
./thin_send /dev/$VG/tlv_source | ./thin_recv /dev/$VG/tlv_target

md5_source=($(md5sum /dev/$VG/tlv_source))
md5_target=($(md5sum /dev/$VG/tlv_target))
[ "$md5_source" = "$md5_target" ] || exit 10

# change the last, partial chunk, and send the difference
dd if=/dev/urandom of=/dev/$VG/tlv_source bs=4k count=1 seek=$((chunk / 4096 + 1)) oflag=direct

lvcreate --snapshot /dev/$VG/tlv_source -n snap_source1
./thin_send /dev/$VG/snap_source0 /dev/$VG/snap_source1 | ./thin_recv /dev/$VG/tlv_target

md5_source=($(md5sum /dev/$VG/tlv_source))
md5_target=($(md5sum /dev/$VG/tlv_target))
[ "$md5_source" = "$md5_target" ] || exit 10

lvremove --force /dev/$VG/snap_source0
lvremove --force /dev/$VG/snap_source1
lvremove --force /dev/$VG/tlv_source
lvremove --force /dev/$VG/tlv_target
lvremove --force /dev/$VG/tpool_src

exit 0
