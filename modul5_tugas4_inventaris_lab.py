# 1.4 Operasi Selisih Himpunan Inventaris Workstation Lab

semua_workstation = {"PC-01", "PC-02", "PC-03", "PC-04", "PC-05", "PC-06"}
terpasang_python = {"PC-01", "PC-03", "PC-05"}

belum_terpasang = sorted(semua_workstation - terpasang_python)

print("Total workstation :", sorted(semua_workstation))
print("Sudah ada Python  :", sorted(terpasang_python))
print("Belum ada Python  :", belum_terpasang)
