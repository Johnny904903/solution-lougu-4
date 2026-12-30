# AT_jag2018summer_day2_j AB Sort

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_jag2018summer_day2_j

## 题目描述

你有一个长度为 $N$、有且仅有 $A$ 和 $B$ 的字符串。你需要处理$Q$次询问。

对于第$i$次询问，你会得到 $l_i$ 和 $r_i$ 两个数。之后，对于每一个 $x$ （$l_i\le x \le r_i$）, $s_x$ 更改为另一个字母，就是 $A$ 改为 $B$ ， $B$ 改为 $A$ 。

每次查询后，你需要计算函数 $f$（$B+s+A$）,即在字符串$s$前添加一个$B$,后添加一个$A$。给定字符串 $t$ 。函数 $f$（$t$） 的返回值是一个非负整数。$f$（$t$）函数应遵循一下更改规则：

- 对于字符串$t$中所有形如$BA$的字串,请用形如$AB$的字串代替。

- $f$（$t$）函数的返回值是将字符串 $t$ 变成没有形如$BA$的字串所需要的替换次数。

例如$f$（$ABAB$）的返回值为$1$，$f$（$BBAA$）的返回值为$3$，$f$（$AAA$）的返回值为$0$。

## 输入格式

输入一共$Q+3$行。

第一行共一个正整数$N$。

第二行有一个长度为$N$的字符串$s$。

第三行有一个正整数$Q$。

之后$Q$行每一行两个正整数$l_i$与$r_i$。

## 输出格式

输出一共$Q$行。

每一行有一个正整数$f$（$A+B+s$）。

## 样例

### 样例输入 #1

```text
5
BAABA
2
1 3
0 2
```

### 样例输出 #1

```text
6
6
```

### 样例输入 #2

```text
1
A
2
0 0
0 0
```

### 样例输出 #2

```text
2
2
```

## 提示

- $1$ $\le$ $N$ $\le$ $200000$

- |$s$| = $N$

- 字符串$s$只包含$A$和$B$两种字符。

- $1$ $\le$ $Q$ $\le$ $200000$

- $0$ $\le$ $l_i$ $\le$ $r_i$ $\le$ $N-1$

- $N，Q，l_i，r_i$ 都是整数。

### 样例解释

在第一次查询后，字符串$s$被更改为了$BBBAA$，所以需要排序的字符串为$BBBBAAA$，即输出$f$（$BBBBAAA$）的值。第二次查询后，字符串$s$被更改为了$AAAAA$,所以需要排序的字符串为$BAAAAAA$，即输出$f$（$BAAAAAA$）的值。

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_jag2018summer_day2_j AB Sort

- 作者：ini2015_____（UID 1423269）
- 发布时间：2025-12-22 12:15
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/f3qqax0c

模拟赛 T1，写篇题解。

首先发现我只需要最后一个 `A` 走到对应位置 $p$ 即可，考虑其会在一个位置滞留一段时间，找到其最晚滞留的时间即可。

如果说我有一段 `A...`，后面有 $x$ 个 `A` 且第一个 `A` 在位置 $i$，假如最后一个 `A` 在这一段 `A` 滞留了，那么我们可以推出来最后一个 `A` 到终点 $p$ 的时间为 $2x+i-2-p$，于是我们使用线段树维护 $2x+i$ 的最大值，其中 $x$ 是后缀 `A` 的个数。

时间复杂度 $O(n\log n)$。
```
const int N=2e5+5,inf=1e9+7;
int n,q,T;
int a[N];
struct Node{int v,sum,v0,sum0;}tr[N<<2];
bool lazy[N<<2];
#define mid ((l+r)>>1)
#define lson u<<1,l,mid
#define rson u<<1|1,mid+1,r 
#define root 1,1,n+2
void pushup(int u){
	tr[u].sum=tr[u<<1].sum+tr[u<<1|1].sum;
	tr[u].sum0=tr[u<<1].sum0+tr[u<<1|1].sum0;
	tr[u].v=max(tr[u<<1].v+2*tr[u<<1|1].sum,tr[u<<1|1].v);
	tr[u].v0=max(tr[u<<1].v0+2*tr[u<<1|1].sum0,tr[u<<1|1].v0);
}
void cover(int u){
	swap(tr[u].v,tr[u].v0);
	swap(tr[u].sum,tr[u].sum0);
	lazy[u]^=1;
}
void pushdown(int u){
	if(lazy[u])cover(u<<1),cover(u<<1|1);
	lazy[u]=0;
}
void build(int u,int l,int r){
	if(l==r){
		tr[u].v=l+2*a[l];
		tr[u].v0=l+2*(!a[l]);
		tr[u].sum=a[l];
		tr[u].sum0=(!a[l]);
		return ;
	}
	build(lson),build(rson);
	pushup(u);
}
void modify(int u,int l,int r,int x,int y){
	if(x<=l&&r<=y)return cover(u);
	pushdown(u);
	if(x<=mid)modify(lson,x,y);
	if(y> mid)modify(rson,x,y);
	pushup(u);
}
int main(){
	freopen("medium.in","r",stdin);
	freopen("medium.out","w",stdout);
	n=read();
	a[1]=0,a[n+2]=1;
	for(int i=2;i<=n+1;i++)a[i]='B'-getc();
	build(root);
	q=read();
	while(q--){
		int l=read()+2,r=read()+2;
		modify(root,l,r);
		int ans=tr[1].v-2-tr[1].sum;
		printf("%d\n",ans);
	}
	return 0;
}
//  Think twice,code once
```

---

### 题解 2：题解：AT_jag2018summer_day2_j AB Sort

- 作者：bsdsdb（UID 790188）
- 发布时间：2024-12-07 22:51
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vt7qcce0

题意：给一个 01 串 $s$，维护下列两种操作：

- 将一个区间 01 反转；
- 求多少次「同时将所有 `10` 换成 `01`」的操作后 `10` 不是 $s$ 子串。

保证 $s$ 永远以 `1` 开头，`0` 结尾。

考虑将所有 `1` 换成 $-1$，`0` 换成 $+1$，做前缀和折线，那么一次操作就是把一个 `\/` 形换成 `/\` 形。最后一次操作前有且仅有一个 `\/` 形，并且其下凹的高度为 $c_0-2$，其中 $c_0$ 是 $s$ 中 `0` 的个数。又不难发现一次操作可以将 $h_l$ 加上 $1$，其中 $h_l$ 是最低的凹的高度。所以第 2 类询问的答案就是 $c_0-2-h_l+1=c_0=h_l-1$. 最低的凹的高度显然就是最小前缀和。所以问题就变成了维护一个 ds：

- 将一个区间所有数自乘 $-1$；
- 查询整体 $1$ 的个数；
- 查询整体最小前缀和。

用线段树即可。

```cpp
#include <bits/stdc++.h>
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/priority_queue.hpp>
#include <ext/pb_ds/exception.hpp>
#include <ext/pb_ds/hash_policy.hpp>
#include <ext/pb_ds/list_update_policy.hpp>
#include <ext/pb_ds/tree_policy.hpp>
#include <ext/pb_ds/trie_policy.hpp>
// using namespace __gnu_pbds;
// tree<int,null_type,less<int>,rb_tree_tag,tree_order_statistics_node_update>T;
using namespace std;
typedef long long ll;
typedef pair<ll, ll> pll;
typedef long double ldb;
//#define umap unordered_map
#define umap __gnu_pbds::cc_hash_table
#define mkp make_pair
#define prque priority_queue
#define emp emplace
#define empb emplace_back
#define empf emplace_front
random_device rndv;
mt19937 rd(rndv());
const ll inf = 0x3f3f3f3f3f3f3f3fll;
const vector<ll> millerrabin = {2, 325, 9375, 28178, 450775, 9780504, 1795265022};
const double eps = 1e-8;
inline void enter(){putchar('\n');}
inline void space(){putchar(' ');}
inline ll readll(){ll ret=0,k=1;char c;do{c=getchar();if(c=='-'){k=-1;}}while(('0'>c)|('9'<c));do{ret=(ret<<3)+(ret<<1)+c-48;c=getchar();}while(('0'<=c)&(c<='9'));return ret*k;}
inline void read(ll&x){x=readll();}
inline char readchar(){char ret;do{ret=getchar();}while(ret<=32);return ret;}
inline void read(char&x){x=readchar();}
inline string readstr(){string ret;char c;do{c=getchar();}while(c<=32);do{ret+=c;c=getchar();}while((c>32)&(c!=EOF));return ret;}
inline void read(string&x){x=readstr();}
inline void write(ll x){if(!x){putchar('0');return;}if(x<0){putchar('-');x*=-1;}char op[20]={};ll cur=0;while(x){op[++cur]=x%10+48;x/=10;}while(cur){putchar(op[cur--]);}}
inline ostream& operator<<(ostream& out, __int128 x){if(!x){out<<"0";return out;}if(x<0){out<<"-";x*=-1;}char op[40]={};ll cur=0;while(x){op[++cur]=x%10+48;x/=10;}while(cur){out<<op[cur--];}return out;}
// -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

const ll MAXN = 1e6 + 5;

ll n;
string s;

struct setGree {
	#define l(x) (x<<1)
	#define r(x) ((x<<1)|1)
	#define mid ((lx+rx)>>1)
	ll size, sm[MAXN], qz[2][MAXN], rev[MAXN], cnt[2][MAXN];
	
	void psd(ll x) {
		if (rev[x]) {
			sm[x] *= -1;
			qz[0][x] *= -1;
			qz[1][x] *= -1;
			swap(qz[0][x], qz[1][x]);
			swap(cnt[0][x], cnt[1][x]);
		}
		if (x < size) {
			rev[l(x)] ^= rev[x];
			rev[r(x)] ^= rev[x];
		}
		rev[x] = 0;
	}
	void psu(ll x) {
		psd(l(x)), psd(r(x));
		sm[x] = sm[l(x)] + sm[r(x)];
		qz[0][x] = min(qz[0][l(x)], sm[l(x)] + qz[0][r(x)]);
		qz[1][x] = max(qz[1][l(x)], sm[l(x)] + qz[1][r(x)]);
		cnt[0][x] = cnt[0][l(x)] + cnt[0][r(x)];
		cnt[1][x] = cnt[1][l(x)] + cnt[1][r(x)];
	}
	void build(ll x, ll lx, ll rx, string& s) {
		if (lx == rx) {
			if (lx < s.size()) {
				if (s[lx] == '1') {
					sm[x] = qz[0][x] = qz[1][x] = -1;
					cnt[1][x] = 1, cnt[0][x] = 0;
				} else {
					sm[x] = qz[0][x] = qz[1][x] = 1;
					cnt[0][x] = 1, cnt[1][x] = 0;
				}
			} else {
				sm[x] = 0;
				qz[0][x] = inf, qz[1][x] = ~inf;
				cnt[0][x] = cnt[1][x] = 0;
			}
			rev[x] = 0;
			return;
		}
		build(l(x), lx, mid, s), build(r(x), mid + 1, rx, s);
		psu(x);
	}
	void init(string s) {
		size = 1;
		while (size < s.size()) {
			size <<= 1;
		}
		build(1, 1, size, s);
	}
	void mdf(ll x, ll lx, ll rx, ll l, ll r) {
		if (r < lx || rx < l) {
			return;
		}
		if (l <= lx && rx <= r) {
			psd(x);
			rev[x] = 1;
			psd(x);
			return;
		}
		psd(x);
		mdf(l(x), lx, mid, l, r);
		mdf(r(x), mid + 1, rx, l, r);
		psu(x);
	}
	void mdf(ll l, ll r) {
		mdf(1, 1, size, l, r);
	}
	array<ll, 3> qry(ll x, ll lx, ll rx, ll l, ll r) { // cnt0, qzmin, sum
		if (r < lx || rx < l) {
			return {0, inf, 0};
		}
		psd(x);
		if (l <= lx && rx <= r) {
			return {cnt[0][x], qz[0][x], sm[x]};
		}
		auto lq = qry(l(x), lx, mid, l, r), rq = qry(r(x), mid + 1, rx, l, r);
		return {lq[0] + rq[0], min(lq[1], lq[2] + rq[1]), lq[2] + rq[2]};
	}
	ll qry(ll l, ll r) {
		auto tmp = qry(1, 1, size, l, r);
		return tmp[0] - tmp[1] - 1;
	}
	void deb(ll x, ll lx, ll rx) {
		cerr << x << "[" << lx << "," << rx << "] cnt=(" << cnt[0][x] << "," << cnt[1][x]
			<< ") qz=(" << qz[0][x] << "," << qz[1][x] << ") sum=" << sm[x] << endl;
		cerr << "rev=" << rev[x] << endl;
		if (lx < rx) {
			deb(l(x), lx, mid);
			deb(r(x), mid + 1, rx);
		}
	}
} st;

int main() {
	read(n);
	read(s);
	s = "B" + s + "A";
	for (char& c : s) {
		if (c == 'A') {
			c = '0';
		} else {
			c = '1';
		}
	}
	s = '[' + s;
	st.init(s);
	ll q;
	read(q);
	while (q--) {
		ll l, r;
		read(l), read(r);
		l += 2, r += 2;
		st.mdf(l, r);
		write(st.qry(1, n + 2)), enter();
	}
	return 0;
}

;             ;;;;;;;;;;;         ;
;                      ;         ; ;
;                    ;          ;   ;
;                   ;          ;     ;
;                 ;           ;;;;;;;;;
;               ;            ;         ;
;              ;            ;           ;
;;;;;;;;;;;   ;;;;;;;;;;   ;             ;

   ;                        ;
  ;                          ;
 ;                            ;
;                              ;
;                              ;
;                              ;
 ;                            ;
  ;         ;;          ;;   ;
   ;        ;;          ;;  ;
```

---

