#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Headless Edge assertion suite for MemoBox.

Usage:
    python tests/headless_tests.py
    npm test

No third-party packages required. Uses Microsoft Edge (or Chrome via EDGE_PATH)
in headless mode against a temporary copy of index.html with window.__moyu hooks.
"""
import html as html_mod
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

for _stream in (sys.stdout, sys.stderr):
    if _stream is not None and hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


driver_template = r'''
window.addEventListener('load', function(){
  setTimeout(function(){
    var results = [];
    function assert(name, cond, detail){
      results.push({name:name, pass:!!cond, detail: detail===undefined ? '' : String(detail)});
    }
    var M_API = window.__moyu;
    try{
      // ---- 0. test hook & version ----
      assert('test hook exists and APP_VERSION matches package.json (' + EXPECTED_VERSION + ')', M_API && M_API.version()===EXPECTED_VERSION, M_API && M_API.version());

      // ---- A. Number Code Hell ----
      M_API.lang('zh');
      M_API.switchGame('code');
      M_API.setDiff('code', 'hell');
      var hellVisible = false;
      var btns = document.getElementById('diffRow').querySelectorAll('[data-diff]');
      for(var i=0;i<btns.length;i++){ if(btns[i].getAttribute('data-diff')==='hell' && btns[i].style.display!=='none') hellVisible = true; }
      assert('hell pill visible on code', hellVisible);

      M_API.switchGame('tetris');
      var hellHiddenOther = true;
      for(var i=0;i<btns.length;i++){ if(btns[i].getAttribute('data-diff')==='hell' && btns[i].style.display!=='none') hellHiddenOther = false; }
      assert('hell pill hidden on other games (tetris)', hellHiddenOther && M_API.getDiff('tetris')!=='hell', 'getDiff(tetris)='+M_API.getDiff('tetris'));

      M_API.switchGame('code');
      M_API.setDiff('code', 'hell');
      M_API.start();
      var cfg = M_API.code.cfg();
      assert('hell cfg: 0-9 repeat, 28 tries, base 600, aOnly', cfg.maxDigits===10 && cfg.rep===true && cfg.tries===28 && cfg.base===600 && cfg.aOnly===true && M_API.CODE.left===28 && M_API.CODE.aOnly===true, JSON.stringify(cfg));

      // Boss's 3 exact examples
      M_API.CODE.secret = [1,2,3,4];
      M_API.CODE.phase = 'input'; M_API.CODE.left = 20; M_API.CODE.guesses = []; M_API.CODE.input = [];
      var fb1 = M_API.code.feedback([1,2,4,3], M_API.CODE.secret);
      [1,2,4,3].forEach(function(d){ M_API.code.input(d); });
      M_API.code.submit();
      assert('boss example 1: 1234 vs 1243 -> msg has "2 个正确" and no B/2B', fb1.a===2 && M_API.msg().indexOf('提示 2 个正确')===0 && M_API.msg().indexOf('B')===-1, M_API.msg());

      M_API.CODE.secret = [3,3,4,4];
      M_API.CODE.phase = 'input'; M_API.CODE.left = 20; M_API.CODE.input = [];
      var fb2 = M_API.code.feedback([4,4,3,3], M_API.CODE.secret);
      [4,4,3,3].forEach(function(d){ M_API.code.input(d); });
      M_API.code.submit();
      assert('boss example 2: 3344 vs 4433 -> msg "提示 0 个正确" (hides 4B)', fb2.a===0 && fb2.b===4 && M_API.msg().indexOf('提示 0 个正确')===0 && M_API.msg().indexOf('4B')===-1, M_API.msg());

      M_API.CODE.phase = 'input'; M_API.CODE.input = [];
      var fb3 = M_API.code.feedback([3,4,3,5], M_API.CODE.secret);
      [3,4,3,5].forEach(function(d){ M_API.code.input(d); });
      M_API.code.submit();
      assert('boss example 3: 3344 vs 3435 -> msg "提示 1 个正确" (hides 2B)', fb3.a===1 && fb3.b===2 && M_API.msg().indexOf('提示 1 个正确')===0 && M_API.msg().indexOf('B')===-1, M_API.msg());

      // History rows don't leak B info (codeFbText / aOnly flags)
      assert('hell history row flags: guesses keep real a/b internally but aOnly true for rendering', M_API.CODE.aOnly===true && M_API.CODE.guesses.length===3 && M_API.CODE.guesses[1].a===0 && M_API.CODE.guesses[1].b===4);

      // English switch keeps hell message + pill label
      M_API.lang('en');
      assert('hell msg after lang switch stays hell-only (no A/B clue hint)', /exact match count/i.test(M_API.msg()) && M_API.msg().indexOf('A/B')===-1, M_API.msg());
      M_API.lang('zh');
      assert('switch back to zh keeps hell hint not A/B legend', M_API.msg().indexOf('位置+数字都对')>=0 && M_API.msg().indexOf('A/B')===-1, M_API.msg());

      // Rule card contains hell explanation
      assert('rule.code (zh) documents hell rule & examples', M_API.t('rule.code').indexOf('地狱')>=0 && M_API.t('rule.code').indexOf('4433')>=0 && M_API.t('rule.code').indexOf('28 次')>=0 && M_API.t('rule.code').indexOf('20 次')===-1);
      assert('rule.code (en) documents hell rule', (function(){ M_API.lang('en'); var s=M_API.t('rule.code'); M_API.lang('zh'); return s.indexOf('Hell')>=0 && s.indexOf('4433')>=0 && s.indexOf('28 tries')>=0 && s.indexOf('20 tries')===-1; })());

      // Hell win scoring: first-try win = base 600
      M_API.switchGame('code'); M_API.setDiff('code','hell'); M_API.start();
      M_API.CODE.secret = [5,6,7,8]; M_API.CODE.phase='input'; M_API.CODE.guesses=[]; M_API.CODE.left=20; M_API.CODE.input=[];
      var sBefore = M_API.score();
      [5,6,7,8].forEach(function(d){ M_API.code.input(d); });
      M_API.code.submit();
      assert('hell win on 1st try awards base 600 and win phase', M_API.CODE.phase==='win' && M_API.score()-sBefore===600, 'phase='+M_API.CODE.phase+' delta='+(M_API.score()-sBefore));

      // Non-hell regression: normal mode still reports B
      M_API.setDiff('code', 'normal'); M_API.start();
      M_API.CODE.secret=[1,2,3,4]; M_API.CODE.phase='input'; M_API.CODE.left=8; M_API.CODE.input=[]; M_API.CODE.guesses=[];
      [1,2,4,3].forEach(function(d){ M_API.code.input(d); });
      M_API.code.submit();
      assert('normal mode regression: still shows A & B (2A 2B)', M_API.msg().indexOf('2A 2B')===0 && M_API.CODE.aOnly===false, M_API.msg());

      // ---- B. Sudoku Notes ----
      M_API.lang('zh');
      M_API.switchGame('sudoku'); M_API.setDiff('sudoku', 'hard'); // 9x9 for box 3x3 test
      var SU = M_API.SU;
      assert('sudoku 9x9 hard init: n=9 notes matrix ready, noteMode false', SU.n===9 && SU.notes.length===9 && SU.noteMode===false);

      // Ready-state click on Notes button toggles notes, does NOT start game
      var cv = document.getElementById('gameCanvas') || document.querySelector('canvas');
      function canvasClick(x, y){
        var r = cv.getBoundingClientRect();
        cv.dispatchEvent(new MouseEvent('click', {clientX: r.left + x*(r.width/360), clientY: r.top + y*(r.height/360), bubbles:true, button:0}));
      }
      function canvasMouseDown(x, y, btn){
        var r = cv.getBoundingClientRect();
        cv.dispatchEvent(new MouseEvent('mousedown', {clientX: r.left + x*(r.width/360), clientY: r.top + y*(r.height/360), bubbles:true, button:btn||0}));
      }
      var nr = M_API.su.noteRect();
      canvasClick(nr.x+nr.w/2, nr.y+nr.h/2);
      assert('ready-state click on Notes button toggles noteMode WITHOUT starting game', SU.noteMode===true && M_API.state().running===false, JSON.stringify(M_API.state()));
      // N key in ready state toggles back
      document.dispatchEvent(new KeyboardEvent('keydown', {key:'n', bubbles:true}));
      assert('ready-state N key toggles noteMode off without starting', SU.noteMode===false && M_API.state().running===false);

      M_API.start();
      M_API.su.noteToggle(); // noteMode on
      // find an empty non-given cell
      var er=-1, ec=-1;
      for(var r=0;r<SU.n;r++) for(var c=0;c<SU.n;c++) if(!SU.given[r][c] && !SU.board[r][c] && er<0){ er=r; ec=c; }
      SU.sel = er*SU.n + ec;
      M_API.su.input(5);
      assert('note mode: input(5) writes pencil bit, not board digit', SU.board[er][ec]===0 && (SU.notes[er][ec]&(1<<4))!==0, 'notes='+SU.notes[er][ec]);
      M_API.su.input(5);
      assert('note mode: input(5) again removes pencil bit', (SU.notes[er][ec]&(1<<4))===0);
      M_API.su.input(5);
      M_API.su.input(7); // put bits 5 and 7

      // place a real digit in same row/col/box to trigger auto-elimination
      M_API.su.noteToggle(); // off (fill mode)
      // find target empty cell in same row as (er,ec)
      var tr=er, tc=-1;
      for(var c=0;c<SU.n;c++) if(c!==ec && !SU.given[tr][c] && !SU.board[tr][c]){ tc=c; break; }
      SU.sel = tr*SU.n + tc;
      // pre-seed notes with 5 and 7 at target, and control cell far away
      SU.notes[tr][tc] = (1<<4) | (1<<6);
      var farR=(er+5)%SU.n, farC=(ec+5)%SU.n;
      if(SU.given[farR][farC] || SU.board[farR][farC] || farC===tc || (Math.floor(farR/3)===Math.floor(er/3)&&Math.floor(farC/3)===Math.floor(ec/3))){ farR=er; farC=(ec+3)%9; }
      SU.notes[farR][farC] = (1<<4) | (1<<6);
      M_API.su.input(5); // place 5
      assert('fill mode: placing 5 writes board, clears own notes, eliminates 5 in same row but keeps 7', SU.board[tr][tc]===5 && SU.notes[tr][tc]===0 && (SU.notes[er][ec]&(1<<4))===0 && (SU.notes[er][ec]&(1<<6))!==0, 'er notes='+SU.notes[er][ec]);
      assert('auto-eliminate scope: unrelated cell keeps candidate 5 (row/col/box related cleared)', (function(){
        var related=(farR===tr)||(farC===tc)||(Math.floor(farR/3)===Math.floor(tr/3)&&Math.floor(farC/3)===Math.floor(tc/3));
        var has5=(SU.notes[farR][farC]&(1<<4))!==0;
        return related ? !has5 : has5;
      })(), 'far=('+farR+','+farC+') tr='+tr+' tc='+tc+' notes='+SU.notes[farR][farC]);

      // Score exploit regression: place + clear repeatedly must not inflate score
      // first keep one anchor filled cell so board isn't all empty
      var ar=-1, ac=-1;
      for(var r=0;r<9;r++) for(var c=0;c<9;c++) if(!SU.given[r][c] && !SU.board[r][c] && r!==tr && c!==tc){ ar=r; ac=c; break; }
      SU.sel = ar*SU.n + ac; M_API.su.input(3);
      var s0 = M_API.score();
      var scoreSamples = [];
      for(var k=0;k<15;k++){
        SU.sel = tr*SU.n + tc;
        M_API.su.input(6); // fill different value (also should not inflate)
        M_API.su.clear();  // clear placed digit
        scoreSamples.push(M_API.score());
      }
      var expectedScore = 0;
      for(var r=0;r<9;r++) for(var c=0;c<9;c++) if(!SU.given[r][c] && SU.board[r][c]) expectedScore++;
      assert('score exploit fixed: 15x fill+clear cycle keeps score = actual filled cells and syncs HUD',
        M_API.score()===expectedScore && scoreSamples.every(function(v){ return v===expectedScore; }) && document.getElementById('score').textContent===String(expectedScore),
        'score='+M_API.score()+' expected='+expectedScore+' hud='+document.getElementById('score').textContent);

      // Note mode Delete clears notes but never deletes placed board digit
      SU.noteMode = true;
      SU.notes[er] = SU.notes[er] || [];
      // pick an already filled cell (place one first)
      var fr=-1, fc=-1;
      for(var r=0;r<9;r++) for(var c=0;c<9;c++) if(!SU.given[r][c] && SU.board[r][c]){ fr=r; fc=c; }
      SU.sel = fr*9+fc; SU.notes[fr][fc] = (1<<2);
      M_API.su.clear();
      assert('note-mode Delete only clears pencil marks, preserves placed digit', SU.board[fr][fc]!==0 && SU.notes[fr][fc]===0);

      // 4x4 / 6x6 note matrix sizes
      M_API.setDiff('sudoku', 'easy');
      assert('sudoku easy 4x4 notes dims match n=4', SU.n===4 && SU.notes.length===4 && SU.notes[0].length===4);
      M_API.setDiff('sudoku', 'normal');
      assert('sudoku normal 6x6 notes dims match n=6', SU.n===6 && SU.notes.length===6 && SU.notes[0].length===6);

      // ---- C. Tetris HOLD + Ghost ----
      M_API.switchGame('tetris'); M_API.setDiff('tetris', 'normal');
      M_API.start();
      var TET = M_API.TET;
      assert('tetris ghostY >= cur.y and next step collides', (function(){
        var gy = M_API.tet.ghostY();
        return gy>=TET.cur.y && (M_API.tet.collide(TET.cur.shape, TET.cur.x, gy+1) || gy+1>=TET.rows);
      })(), 'gy='+M_API.tet.ghostY()+' y='+TET.cur.y);

      var firstIdx = TET.cur.idx;
      document.dispatchEvent(new KeyboardEvent('keydown', {key:'c', bubbles:true}));
      assert('C key holds current piece, canHold=false', TET.hold===firstIdx && TET.cur && TET.cur.idx!==undefined && TET.canHold===false, 'hold='+TET.hold+' cur='+(TET.cur&&TET.cur.idx));

      TET.acc = 250;
      var blockedIdx = TET.cur.idx;
      document.dispatchEvent(new KeyboardEvent('keydown', {key:'c', bubbles:true}));
      assert('cannot hold twice before locking', TET.hold===firstIdx && TET.cur.idx===blockedIdx && TET.canHold===false);

      // Ctrl+C must NOT trigger hold
      TET.canHold = true;
      var beforeCtrlHold = TET.hold, beforeCtrlCur = TET.cur.idx;
      document.dispatchEvent(new KeyboardEvent('keydown', {key:'c', ctrlKey:true, bubbles:true}));
      assert('Ctrl+C does NOT trigger hold (modifier guard)', TET.hold===beforeCtrlHold && TET.cur.idx===beforeCtrlCur && TET.canHold===true);

      // Mouse click on HOLD box triggers hold, resets acc
      TET.acc = 300;
      var hr = M_API.tet.holdRect();
      var holdBeforeClick = TET.hold;
      canvasMouseDown(hr.x+hr.w/2, hr.y+hr.h/2, 0);
      assert('clicking HOLD box swaps piece, sets canHold=false and resets TET.acc=0', TET.hold===blockedIdx && TET.cur.idx===holdBeforeClick && TET.canHold===false && TET.acc===0, 'hold='+TET.hold+' cur='+TET.cur.idx);

      // Lock piece -> next spawn re-enables hold
      TET.cur.y = M_API.tet.ghostY(); M_API.tet.lock();
      assert('after locking piece, canHold becomes true again', TET.canHold===true);

      // Pause blocks hold
      M_API.tet.hold(); // hold once so canHold=false; then reset canHold via lock and pause
      TET.cur.y = M_API.tet.ghostY(); M_API.tet.lock();
      // dispatch Space to pause
      document.dispatchEvent(new KeyboardEvent('keydown', {code:'Space', key:' ', bubbles:true}));
      var pausedHold = TET.hold;
      document.dispatchEvent(new KeyboardEvent('keydown', {key:'c', bubbles:true}));
      assert('paused tetris ignores hold', TET.hold===pausedHold && M_API.state().paused===true);
      M_API.restart(); // clean restart unpauses

      // ---- D. Minesweeper chord ----
      M_API.switchGame('mine');
      M_API.start();
      var M = M_API.M;
      // Build deterministic 9x9 grid: single mine at (4,4), compute n everywhere
      var ring = [[1,1],[1,3],[1,5],[3,5],[5,5],[5,3],[5,1],[3,1],[4,4]];
      var ringMap = {}; ring.forEach(function(p){ ringMap[p[0]+','+p[1]] = true; });
      for(var r=0;r<9;r++) for(var c=0;c<9;c++) M.grid[r][c] = {mine:!!ringMap[r+','+c], open:false, flag:false, n:0};
      for(var r=0;r<9;r++) for(var c=0;c<9;c++){
        if(M.grid[r][c].mine) continue;
        var nb = M_API.mine.neighbors(r,c), cnt=0;
        for(var k=0;k<nb.length;k++) if(M.grid[nb[k][0]][nb[k][1]].mine) cnt++;
        M.grid[r][c].n = cnt;
      }
      M.mines = 9; M.started = true; M.over = false; M.openCount = 1; M.flags = 1;
      // Open (3,3) which has n=1 (adjacent to mine 4,4)
      M.grid[3][3].open = true;
      // insufficient flags first -> chord must return false
      var rInsufficient = M_API.mine.chord(3,3);
      assert('mine chord with too few flags does nothing', rInsufficient===false && M.grid[3][2].open===false);

      // Flag the mine (4,4), then chord (3,3) -> all other 7 neighbors open, mine stays closed, not over
      M.grid[4][4].flag = true;
      var rOk = M_API.mine.chord(3,3);
      var allSevenOpen = true;
      var nb33 = M_API.mine.neighbors(3,3);
      for(var k=0;k<nb33.length;k++){
        var nr2=nb33[k][0], nc2=nb33[k][1];
        if(nr2===4 && nc2===4){ if(M.grid[nr2][nc2].open) allSevenOpen=false; }
        else if(!M.grid[nr2][nc2].open) allSevenOpen=false;
      }
      assert('mine chord expands 7 safe neighbors, keeps flagged mine closed, game alive', rOk===true && allSevenOpen && M.over===false, 'rOk='+rOk+' over='+M.over);

      // Wrong flag -> boom
      M.over = false; M.started = true;
      M.grid[4][4].flag = false;
      M.grid[4][3].flag = true; // wrong flag next to (3,3) which has n=1
      // ensure (3,3) chord hits mine among unflagged neighbors
      var rBoom = M_API.mine.chord(3,3);
      assert('mine chord with wrong flag hits mine and ends game', rBoom===true && M.over===true && M_API.state().runState==='over');

      // Chord triggering level-clear (1 mine board, unopened cells all connected -> clear) must not throw and must advance level
      M_API.start();
      for(var r=0;r<9;r++) for(var c=0;c<9;c++) M.grid[r][c] = {mine:(r===4&&c===4), open:false, flag:false, n:0};
      for(var r=0;r<9;r++) for(var c=0;c<9;c++){
        if(M.grid[r][c].mine) continue;
        var nb = M_API.mine.neighbors(r,c), cnt=0;
        for(var k=0;k<nb.length;k++) if(M.grid[nb[k][0]][nb[k][1]].mine) cnt++;
        M.grid[r][c].n = cnt;
      }
      M.mines=1; M.started=true; M.over=false; M.openCount=1; M.level=1; running=true; paused=false;
      M.grid[3][3].open = true; M.grid[4][4].flag = true; M.flags=1;
      var lvBefore = M.level;
      M_API.mine.chord(3,3);
      assert('mine chord clearing board advances level cleanly without t() error', M.level===lvBefore+1 && M_API.state().runState==='over');

      // dblclick and middle-click bindings reach chord
      M_API.start();
      for(var r=0;r<9;r++) for(var c=0;c<9;c++) M.grid[r][c] = {mine:(r===8&&c===8), open:false, flag:false, n:0};
      for(var r=0;r<9;r++) for(var c=0;c<9;c++){
        if(M.grid[r][c].mine) continue;
        var nb = M_API.mine.neighbors(r,c), cnt=0;
        for(var k=0;k<nb.length;k++) if(M.grid[nb[k][0]][nb[k][1]].mine) cnt++;
        M.grid[r][c].n = cnt;
      }
      M.mines=1; M.started=true; M.over=false; M.openCount=1;
      M.grid[7][7].open = true; M.grid[8][8].flag = true; M.flags=1; M.openCount=1;
      var cs = 360/M.cols;
      canvasMouseDown((7+0.5)*cs, (7+0.5)*cs, 1); // middle-click at row 7 col 7 -> (r=7,c=7)
      var midOpenOk = M.grid[6][6].open===true && M.grid[6][7].open===true;
      assert('middle-click (button 1) on revealed number triggers chord', midOpenOk);

      // ---- E. Feature discovery hints (NEW badge until used once) ----
      M_API.lang('zh');
      ['note','chord','hold'].forEach(function(f){ M_API.resetFeat(f); });

      M_API.switchGame('sudoku'); M_API.setDiff('sudoku', 'normal');
      var suHint0 = M_API.keysHintHTML();
      assert('feature tip: sudoku NEW badge shown in ready state before notes used', suHint0.indexOf('new-pill')>=0 && suHint0.indexOf('N 笔记')>=0, suHint0);
      M_API.su.noteToggle();
      assert('feature tip: using notes once removes NEW badge and persists flag', M_API.keysHintHTML().indexOf('new-pill')===-1 && M_API.featUsed('note')===true);
      M_API.switchGame('sudoku');
      assert('feature tip: re-entering sudoku ready state keeps NEW badge hidden after use', M_API.keysHintHTML().indexOf('new-pill')===-1);
      M_API.resetFeat('note');
      assert('feature tip: clearing stored flag brings NEW badge back', M_API.keysHintHTML().indexOf('new-pill')>=0);

      M_API.resetFeat('chord'); M_API.switchGame('mine');
      var mineBadgeReady = M_API.keysHintHTML().indexOf('new-pill')>=0;
      M_API.start();
      var MG = M_API.M;
      var cring = [[1,1],[1,3],[1,5],[3,5],[5,5],[5,3],[5,1],[3,1],[4,4]];
      var cringMap = {}; cring.forEach(function(p){ cringMap[p[0]+','+p[1]] = true; });
      for(var r=0;r<9;r++) for(var c=0;c<9;c++) MG.grid[r][c] = {mine:!!cringMap[r+','+c], open:false, flag:false, n:0};
      for(var r=0;r<9;r++) for(var c=0;c<9;c++){
        if(MG.grid[r][c].mine) continue;
        var nb = M_API.mine.neighbors(r,c), cnt=0;
        for(var k=0;k<nb.length;k++) if(MG.grid[nb[k][0]][nb[k][1]].mine) cnt++;
        MG.grid[r][c].n = cnt;
      }
      MG.mines = 9; MG.started = true; MG.over = false; MG.flags = 1;
      MG.grid[3][3].open = true; MG.grid[4][4].flag = true;
      var rcFeat = M_API.mine.chord(3,3);
      M_API.switchGame('mine');
      assert('feature tip: mine NEW badge shown before use and removed after real chord', mineBadgeReady && rcFeat===true && M_API.featUsed('chord')===true && M_API.keysHintHTML().indexOf('new-pill')===-1);

      M_API.resetFeat('hold'); M_API.switchGame('tetris');
      var tetBadgeReady = M_API.keysHintHTML().indexOf('new-pill')>=0;
      M_API.start();
      var thFeat = M_API.tet.hold();
      M_API.switchGame('tetris');
      assert('feature tip: tetris NEW badge shown before use and removed after hold used', tetBadgeReady && thFeat===true && M_API.featUsed('hold')===true && M_API.keysHintHTML().indexOf('new-pill')===-1);

      M_API.switchGame('snake');
      assert('feature tip: other games (snake) never show NEW badge', M_API.keysHintHTML().indexOf('new-pill')===-1);

      // ---- F. Update card notes layout & periodic-check snooze helpers ----
      var csUp = window.getComputedStyle(document.getElementById('upNotes'));
      assert('update notes CSS: left-aligned, vertically scrollable, relaxed max-height', csUp.textAlign==='left' && csUp.overflowY==='auto' && parseInt(csUp.maxHeight,10)>=100, csUp.textAlign+' '+csUp.overflowY+' '+csUp.maxHeight);

      var U = window.__moyuUpd;
      U.clearLater();
      var baseT = 1000000000;
      var rBefore = U.shouldRemind({version:'1.10.2'}, baseT);
      U.markLater('1.10.2', baseT);
      var rSnoozed = !U.shouldRemind({version:'1.10.2'}, baseT + 3600*1000);
      var rExpired = U.shouldRemind({version:'1.10.2'}, baseT + 25*3600*1000);
      var rNewVer = U.shouldRemind({version:'1.10.3'}, baseT + 3600*1000);
      assert('update snooze: Later snoozes same version for 24h but not newer versions', rBefore && rSnoozed && rExpired && rNewVer);
      assert('update snooze: canAutoShow suppresses popup mid-game / with other overlays, allows when paused or ready',
        U.canAutoShow(true,false,false,false)===false &&
        U.canAutoShow(true,true,false,false)===true &&
        U.canAutoShow(false,false,false,false)===true &&
        U.canAutoShow(true,true,true,false)===false &&
        U.canAutoShow(false,false,false,true)===false);
      U.clearLater();

      // all 16 games x 2 languages hints must fit inside fixed .keys box without wrapping/clipping
      var hintBad = [];
      var allGames = ['snake','g2048','mine','brick','tetris','memory','shooter','gomoku','flappy','sudoku','sokoban','puzzle','word','hg','code','bottle'];
      allGames.forEach(function(g){
        ['zh','en'].forEach(function(lg){
          M_API.lang(lg); M_API.switchGame(g);
          var kh = document.getElementById('keysHint');
          if(kh.scrollHeight > kh.clientHeight + 1 || kh.scrollWidth > kh.clientWidth) hintBad.push(g+'_'+lg+'(sh='+kh.scrollHeight+')');
        });
      });
      M_API.lang('zh'); M_API.switchGame('snake');
      assert('all 32 game/language hint lines fit without overflow', hintBad.length===0, hintBad.join(','));

      // clean localStorage flags left by tests
      ['note','chord','hold'].forEach(function(f){ M_API.resetFeat(f); });

      // reset clean state for user (don't leave test dirt in localStorage of test profile only - it's isolated anyway)
    }catch(err){
      results.push({name:'UNCAUGHT EXCEPTION: '+err.message, pass:false, detail: err.stack});
    }
    var passCount = results.filter(function(r){return r.pass;}).length;
    var pre = document.createElement('pre');
    pre.id = '__test';
    pre.style.display = 'none';
    pre.textContent = JSON.stringify({pass:passCount, total:results.length, results:results});
    document.body.appendChild(pre);
    document.title = 'DONE_' + passCount + '_' + results.length;
  }, 100);
});
'''


def find_browser():
    candidates = []
    if os.environ.get('EDGE_PATH'):
        candidates.append(os.environ['EDGE_PATH'])
    pf86 = os.environ.get('ProgramFiles(x86)', r'C:/Program Files (x86)')
    pf = os.environ.get('ProgramFiles', r'C:/Program Files')
    local = os.environ.get('LOCALAPPDATA', '')
    candidates += [
        os.path.join(pf86, r'Microsoft\Edge\Application\msedge.exe'),
        os.path.join(pf, r'Microsoft\Edge\Application\msedge.exe'),
        os.path.join(local, r'Microsoft\Edge\Application\msedge.exe') if local else '',
        os.path.join(pf, r'Google\Chrome\Application\chrome.exe'),
        os.path.join(pf86, r'Google\Chrome\Application\chrome.exe'),
        shutil.which('msedge') or '',
        shutil.which('chrome') or '',
    ]
    for c in candidates:
        if c and os.path.isfile(c):
            return c
    raise RuntimeError('Microsoft Edge not found; set EDGE_PATH to msedge.exe')


def main():
    with io.open(os.path.join(ROOT, 'package.json'), encoding='utf-8') as f:
        expected_version = json.load(f)['version']
    with io.open(os.path.join(ROOT, 'index.html'), encoding='utf-8') as f:
        html = f.read()

    driver = ('<script>window.EXPECTED_VERSION = ' + json.dumps(expected_version) + ';</script>\n<script>' + driver_template + '</script>')
    html_out = html.replace('</body>', driver + '\n</body>')

    work = tempfile.mkdtemp(prefix='memobox_tests_')
    try:
        test_html = os.path.join(work, 'test_run.html')
        with io.open(test_html, 'w', encoding='utf-8', newline='') as f:
            f.write(html_out)
        profile = os.path.join(work, 'profile')
        env = dict(os.environ)
        for k in ('HTTP_PROXY', 'HTTPS_PROXY', 'http_proxy', 'https_proxy', 'ALL_PROXY', 'all_proxy'):
            env.pop(k, None)
        cmd = [
            find_browser(), '--headless', '--disable-gpu', '--no-sandbox',
            '--no-first-run', '--no-default-browser-check',
            '--user-data-dir=' + profile, '--virtual-time-budget=6000', '--dump-dom',
            'file:///' + test_html.replace('\\', '/'),
        ]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8',
                           errors='replace', timeout=60, env=env)
    finally:
        shutil.rmtree(work, ignore_errors=True)

    m = re.search(r'<pre id="__test"[^>]*>(.*?)</pre>', r.stdout, re.S)
    if not m:
        print('NO TEST OUTPUT FOUND! rc=%s' % r.returncode)
        print('stderr tail:', r.stderr[-1000:])
        print('stdout tail:', r.stdout[-1500:])
        return 2

    data = json.loads(html_mod.unescape(m.group(1)))
    print('MemoBox v%s headless tests: %d / %d PASSED' % (expected_version, data['pass'], data['total']))
    for item in data['results']:
        mark = 'PASS' if item['pass'] else 'FAIL'
        line = '[%s] %s' % (mark, item['name'])
        if not item['pass'] or item['detail']:
            line += '  -> ' + item['detail']
        print(line)
    return 0 if data['pass'] == data['total'] else 1


if __name__ == '__main__':
    sys.exit(main())
