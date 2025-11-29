#!/usr/bin/env python3
"""
Script untuk menginstal modul zis_demo secara manual
"""
import subprocess
import sys
import time

def install_module():
    print("Menginstal modul zis_demo...")
    try:
        # Coba menginstal modul zis_demo
        result = subprocess.run([
            'odoo', 
            '-d', 'odoo', 
            '-i', 'zis_demo', 
            '--stop-after-init'
        ], capture_output=True, text=True)
        
        print("STDOUT:", result.stdout)
        print("STDERR:", result.stderr)
        print("Return code:", result.returncode)
        
        if result.returncode == 0:
            print("Modul zis_demo berhasil diinstal!")
        else:
            print("Gagal menginstal modul zis_demo")
            return False
            
    except Exception as e:
        print(f"Terjadi error saat menginstal modul: {e}")
        return False
    
    return True

if __name__ == "__main__":
    install_module()