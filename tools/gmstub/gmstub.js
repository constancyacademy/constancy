(function () { var L = []; window.__gmLog = L; var ev = function (n) { L.push(n); try { window.SDK_OPTIONS.onEvent({ name: n }); } catch (e) {} };
  window.sdk = { showBanner: function () { L.push('showBanner'); setTimeout(function () { ev('SDK_GAME_PAUSE'); setTimeout(function () { ev('SDK_GAME_START'); }, 2500); }, 300); } };
  setTimeout(function () { ev('SDK_READY'); }, 200); })();
