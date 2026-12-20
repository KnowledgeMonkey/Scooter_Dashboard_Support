"""Run parsed Lisp bodies in the repository's lightweight test interpreter."""
import unittest
import test_normal_mode as base
from test_normal_mode import FORMS, FUNCTIONS

class Review(unittest.TestCase):
    def setUp(self):
        base.NormalModeTests.setUp(self)
        self.state.update({'true':True,'false':False,'nil':None,'t':True,'app-todo':0,
                           'cur-speed-kmh':0,'secret-enabled':False,'cruise-enabled':True,
                           'lev-brk':0,'lev-thr':1,'cruise-blocked':False,'cruise-stop-beep':False})
        self.speed=0
        self.actions=[]

    call=base.NormalModeTests.call

    def ev(self,x,local):
        if isinstance(x,str):
            if x.startswith("0x"): return int(x,16)
            return base.NormalModeTests.ev(self,x,local)
        op,*a=x
        ev=lambda y:self.ev(y,local)
        if op=='cond':
            for test,*body in a:
                if ev(test):return ev(body[0])
            return None
        if op=='let':
            scope=dict(local)
            for k,v in a[0]:scope[k]=ev(v)
            return self.ev(a[1],scope)
        if op=='setq':local[a[0]]=ev(a[1]);return local[a[0]]
        if op=='atomic':return ev(a[0])
        if op=='first':return ev(a[0])[0]
        if op=='=':return ev(a[0])==ev(a[1])
        if op=='!=':return ev(a[0])!=ev(a[1])
        if op=='bitwise-and':return int(ev(a[0])) & int(ev(a[1]))
        if op=='bitwise-or':return int(ev(a[0])) | int(ev(a[1]))
        if op in ('app-adc-override','apply-mode','toggle-lock','app-build-pin','apply-runtime-settings','send-settings','send-data'):
            self.actions.append(op)
            if op=='toggle-lock': self.state['lock']=not self.state['lock']
            return
        return base.NormalModeTests.ev(self,x,local)

    def test_calls(self):
        arity={f[1]:len(f[2]) for f in FORMS if isinstance(f,list) and f and f[0] in ('defun','defunret')}
        def walk(x):
            if not isinstance(x,list) or not x:return
            if isinstance(x[0],str) and x[0] in arity:self.assertEqual(len(x)-1,arity[x[0]],x)
            for v in x:walk(v)
        walk(FORMS)

    def test_brake_and_calibration_disarm(self):
        for brake,stage in [(1,'idle'),(0,'measure')]:
            self.state.update({'lev-brk':brake,'calib-stage':stage,'cruising':True,'cruise-blocked':False})
            self.call('handle-cruise',12)
            self.assertFalse(self.state['cruising'])
            self.assertTrue(self.state['cruise-blocked'])
            self.assertIn('app-adc-override',self.actions)

    def test_lock_rechecked_and_idempotent(self):
        for speed,already in [(1,False),(0,True),(0,False)]:
            self.state['lock']=False
            self.call('app-write',0x70,1)
            self.speed=speed
            self.state['lock']=already
            self.call('app-run-todo')
            self.assertEqual(self.state['lock'],speed==0)
            self.assertEqual(self.state['app-todo'],0)

    def test_conflicting_lock_requests(self):
        for reg in (0x70,0x71):self.call('app-write',reg,1)
        self.call('app-run-todo')
        self.assertNotIn('toggle-lock',self.actions)

    def test_disabled_profile(self):
        self.call('app-write',0x77,1)
        self.assertFalse(self.state['unlock'])
        self.assertEqual(self.state['app-todo'],0)

    def test_diagnostics(self):
        for status in ('exit-error','exit-ok'):self.call('app-check','cache',[status,None])
        self.assertEqual(self.state['last-app-error'],'cache')

    def test_pin_reload(self):
        for model in (0,1,2,3):
            self.actions.clear()
            self.state['model']=model
            self.call('finish-settings-save')
            self.assertEqual('app-build-pin' in self.actions,model!=2)

    def test_cached_lengths(self):
        import re
        sizes={int(x) for x in re.findall(r'\(def app-f-\w+ \(array-create (\d+)\)',base.SOURCE)}
        self.assertTrue(sizes)
        for size in sizes:
            self.state['combo'+str(size)]=size
            self.assertEqual(self.call('combo-buf',size),size)
            self.assertIn('(def combo%d (array-create (+ dl %d)))'%(size,size),base.SOURCE)

if __name__=='__main__':unittest.main()
