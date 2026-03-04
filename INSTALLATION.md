# Red Pitaya Multichannel Analyser - Installation Guide

## Prerequisites
- Red Pitaya board (STEMLAB-10 or STEMLAB-14)
- Red Pitaya OS version 0.97 or later
- Network connection to the board
- Linux/macOS machine for building (or build on the Red Pitaya itself)

## Step-by-Step Installation

### 1. Access Your Red Pitaya Board

First, connect to your Red Pitaya via SSH. Replace `rp-???` with the address shown on the sticker on your board:

```bash
ssh root@rp-???
```

**Default credentials:**
- Username: `root`
- Password: `root`

**Find your Red Pitaya's IP address:**
- Check the LCD display on the board
- Use `ping rp-?????.local` (replace with model)
- Check your router's DHCP clients list

### 2. Clone the Repository

```bash
git clone https://github.com/sefffal/redpitaya-multichannelanalyser.git
cd redpitaya-multichannelanalyser
```

### 3. Set Environment Variables

Set the Red Pitaya installation directory:

```bash
export INSTALL_DIR=/opt/redpitaya
```

*Note: This is the standard location on Red Pitaya OS. Verify with `ls $INSTALL_DIR` to ensure it exists.*

### 4. Build and Install

Run the install command:

```bash
make install
```

The Makefile will:
1. Compile the C++ backend (`controllerhf.so`) 
2. Package all files (HTML, CSS, JS, FPGA bitfile, etc.)
3. Create a ZIP file with the application
4. Install it to `/opt/redpitaya/www/apps/multichannelanalyser`
5. Restart the nginx web server

### 5. Verify Installation

After installation completes, you should see:
```
Install Successful.
To check server output, run:
tail -n0 -f /var/log/redpitaya_nginx/debug.log
```

Check the nginx logs for any errors:

```bash
tail -f /var/log/redpitaya_nginx/debug.log
```

### 6. Access the Application

Open your web browser and navigate to:
```
http://rp-???/apps/multichannelanalyser/
```

The Multichannel Analyser should now appear on your Red Pitaya's home screen.

## Troubleshooting

### Issue: "Could not start the application (ERR3)"
**Cause:** Backend API is not responding
**Solutions:**
- Check nginx is running: `systemctl status redpitaya_nginx`
- Restart nginx: `systemctl restart redpitaya_nginx`
- Check logs: `tail -f /var/log/redpitaya_nginx/debug.log`
- Verify FPGA bitfile loaded: Check for `mcpha.bit` in the app directory

### Issue: Compilation fails with missing headers
**Cause:** `$INSTALL_DIR` not set correctly or Red Pitaya SDK not installed
**Solutions:**
- Verify path: `echo $INSTALL_DIR` should show `/opt/redpitaya`
- Check include files exist: `ls $INSTALL_DIR/include`
- Reinstall Red Pitaya ecosystem if needed

### Issue: WebSocket connection fails
**Cause:** WebSocket port (9002) not accessible
**Solutions:**
- Check firewall rules: `ufw status`
- Ensure port 9002 is open
- Verify socket connection in browser console (F12)

### Issue: Permission denied during install
**Cause:** Not running with root privileges
**Solutions:**
- Use `sudo make install`
- Or SSH as root directly: `ssh root@rp-???`

## Build Process Details

### What the Makefile Does

**make all / make clean**
- Cleans: Removes compiled `.o` files and `controllerhf.so`
- Builds: Compiles C++ backend code using g++

**make install**
1. Creates a ZIP package with:
   - `controllerhf.so` - Backend C++ library
   - HTML/CSS/JavaScript frontend
   - `mcpha.bit` - FPGA bitfile
   - `fpga.conf` - FPGA configuration
   - All assets and vendor libraries

2. Makes filesystem writable: `rw`
3. Extracts to: `/opt/redpitaya/www/apps/multichannelanalyser/`
4. Restarts nginx web server
5. Makes filesystem read-only again: `ro`

### Compiler Information

The build uses cross-compilation:
- Compiler: `arm-linux-gnueabihf-g++`
- C++ Standard: C++11
- Optimization: `-O0` (debug build)
- Flags: `-Wall -fPIC -shared`

Linked libraries:
- `libcryptopp` - Cryptography
- `librpapp` - Red Pitaya API app interface
- `librp` - Red Pitaya API core
- `librp_sdk` - Red Pitaya SDK utilities

## Project Structure After Installation

On the Red Pitaya, the app will be at:
```
/opt/redpitaya/www/apps/multichannelanalyser/
├── index.html           # Main web interface
├── js/
│   └── app.js          # Frontend logic (includes ROI feature)
├── css/
│   └── style.css       # Styling
├── controllerhf.so     # Backend API (compiled)
├── mcpha.bit           # FPGA bitfile
├── fpga.conf           # FPGA config
├── vendor/             # JavaScript libraries (Highcharts, jQuery, etc.)
├── assets/             # Images and icons
└── info/info.json      # App metadata
```

## ROI Feature Integration

Once installed on the Red Pitaya:
1. The ROI controls are built into the main interface
2. Set ROI using the input fields in the "Region of Interest" section
3. Click "SET ROI" to highlight the region on the spectrum
4. Statistics automatically update based on the selected ROI
5. Click "CLEAR ROI" to remove the selection

The ROI bounds are validated to ensure start < end, and normalized to the bin count.

## Uninstalling

To remove the application:

```bash
rm -rf /opt/redpitaya/www/apps/multichannelanalyser/
systemctl restart redpitaya_nginx
```

## Important Notes

⚠️ **Project Status:** According to the README, this project is not maintained and may have compatibility issues with newer Red Pitaya OS versions. The original work is based on Pavel Demin's [red-pitaya-notes](https://pavel-demin.github.io/red-pitaya-notes/). If you encounter issues, that may be a good reference.

✅ **Tested with:** Red Pitaya OS 0.97+
✅ **Compatible Boards:** STEMLAB-10, STEMLAB-14

## Next Steps

1. Test the application in your browser
2. Configure the input channels and sampling
3. Use the ROI feature to analyze specific energy regions
4. Export or save data as needed through the web interface
