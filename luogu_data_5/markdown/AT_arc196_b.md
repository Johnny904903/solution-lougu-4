# AT_arc196_b [ARC196B] Torus Loop

- 难度：提高+/省选−（difficulty=5）
- 标签：并查集, 二分图
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc196_b

## 题目描述

有一个 $H$ 行 $W$ 列网格，每个格点放了一块瓷砖，瓷砖有如下两种：

- 类型 $A$：连接两个相邻边的中点的线段。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc196_b/d2747515a2ec215512bf83f5d3558743e2c2cb99.png)

- 类型 $B$：连接两个相对边的中点的线段。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc196_b/ad3eefae450fa74cae688b9ab5dbf23f13c9e56d.png)

瓷砖可以旋转：$A$ 类瓷砖有四种旋转方式，$B$ 类瓷砖有两种旋转方式。

求出旋转瓷砖的方案数，使得将网格视为环面后，瓷砖上的线不存在“死胡同”。具体地，要求同时满足以下两个条件：

1. 以下两条同时满足或同时不满足：

- $(i,j)$ 有一端点为右边界中点。
- $(i,(j+1)\bmod W)$ 有一端点为左边界中点。

2. 以下两条同时满足或同时不满足：

- $(i,j)$ 有一端点为下边界中点。
- $((i+1)\bmod H,j)$ 有一端点为上边界中点。

符合条件的一种放置：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc196_b/718ebc9e539bfa778a8a904dbc2fe3369bab3213.png)

不符合条件的一种放置：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc196_b/1fffa28afce6afb7f5956230d86ee15ed8eaab7f.png)

多组数据，对 $998244353$ 取模。

## 输入格式

多组数据，对于每组数据：

> $ H $ $ W $
>
> $ S_0 $
>
> $ S_1 $
>
> $ \vdots $
>
> $ S_{H-1} $

## 输出格式

每组数据输出一行，为方案数对 $998244353$ 取模后的值。

## 样例

### 样例输入 #1

```text
3
3 3
AAB
AAB
BBB
3 3
BBA
ABA
AAB
3 4
BAAB
BABA
BBAA
```

### 样例输出 #1

```text
2
0
2
```

## 提示

$ 1\ \le\ T\ \le\ 10^5 $；$ 2\ \le\ H,W \leq 10^6$；$ \sum HW\leq\ 10^6 $。

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_arc196_b Torus Loop

- 作者：EricWan（UID 377873）
- 发布时间：2025-04-07 14:04
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/3mizk8it

赛场上觉得和 CF115C 很像，实际一点关系没有

这个题需要的 trick 很典（？），但是我太菜了想了一个小时

格子分为：

```
+--O--+ +--O--+ +-----+ +-----+ +--O--+ +-----+
|  |  | |  |  | |     | |     | |  |  | |     |
O--+  | |  +--O |  +--O O--+  | |  |  | O-----O
|     | |     | |  |  | |  |  | |  |  | |     |
+-----+ +-----+ +--O--+ +--O--+ +--O--+ +-----+
```

六种。

考虑格子太残忍了，我们观察到每一个格子的线都有两个出点，题目要求经过转化可以被转化为『对于任何一条边，要不然两边的的格子的线都碰到自己，要不然两边的格子里面的线都不碰到自己』，后续我们会将这个性质写为颜色。

因此考虑线。

对于一个 A 类格子，我们发现它的性质就是『对侧线不同色』。\
对于一个 B 类格子，我们发现它的性质就是『临侧线不同色』。

因此我们对每一个线建立一个点，建图跑二分图判断即可，如果是二分图，连通块数为 $k$，答案就是 $2^k$，否则答案就是 $0$。

细节包括：点数可能远大于 $N\times M$，边界的线需要考虑一下。

注意区分『格子』『线』『点』的编号。

代码不算短

```cpp
#include <bits/stdc++.h>
#define multiple_cases(T) signed T; cin >> T; while (T--)
using namespace std;
const int mod = 998244353;
namespace modulo_int {
	#define mint_int long long
	void exgcd(mint_int& x, mint_int& y, mint_int n, mint_int m) {
		if (m) {
			exgcd(y, x, m, n % m);
			y -= n / m * x;
		} else {
			x = 1;
			y = 0;
		}
	}
	mint_int mint_exgcd_a, mint_exgcd_b;
	namespace fixed_modulo {
		#define fixed_mod mod
		struct mint {
			mint_int n;
			mint() : n(0) { }
			mint(const mint_int _n) { n = (_n % fixed_mod + fixed_mod) % fixed_mod; }
			const mint operator+(const mint x) const { return n + x.n; }
			const mint operator-(const mint x) const { return n - x.n; }
			const mint operator*(const mint x) const { return n * x.n; }
			const mint operator%(const mint x) const { return n % x.n; }
			const mint operator|(const mint x) const { return n | x.n; }
			const mint operator&(const mint x) const { return n & x.n; }
			const mint operator^(const mint x) const { return n ^ x.n; }
			const mint operator/(const mint x) const {
				exgcd(mint_exgcd_a, mint_exgcd_b, x.n, fixed_mod);
				return n * mint_exgcd_a;
			}
			template<typename T> mint &operator+=(const T x) { return *this = *this + (mint)x; }
			template<typename T> mint &operator-=(const T x) { return *this = *this - (mint)x; }
			template<typename T> mint &operator*=(const T x) { return *this = *this * (mint)x; }
			template<typename T> mint &operator/=(const T x) { return *this = *this / (mint)x; }
			template<typename T> mint &operator%=(const T x) { return *this = *this % (mint)x; }
			template<typename T> mint &operator|=(const T x) { return *this = *this | (mint)x; }
			template<typename T> mint &operator&=(const T x) { return *this = *this & (mint)x; }
			template<typename T> mint &operator^=(const T x) { return *this = *this ^ (mint)x; }
			mint &operator++() { return *this = n + 1; }
			mint &operator--() { return *this = n - 1; }
			mint operator++(signed) {
				n = ((n + 1 == fixed_mod) ? 0 : (n + 1));
				return n - 1;
			}
			mint operator--(signed) {
				n = (n ? (n - 1) : (fixed_mod - 1));
				return n + 1;
			}
			bool operator<(mint b) { return n < b.n; }
			bool operator<=(mint b) { return n <= b.n; }
			bool operator>(mint b) { return n > b.n; }
			bool operator>=(mint b) { return n >= b.n; }
			bool operator==(mint b) { return n == b.n; }
			bool operator!=(mint b) { return n != b.n; }
			operator mint_int() const { return n; }
			mint operator-() const { return -n; }
		};
		istream &operator>>(istream &A, mint &b) {
			mint_int c;
			A >> c;
			b = c;
			return A;
		}
		ostream &operator<<(ostream &A, mint &b) {
			return A << b.n;
		}
		#undef fixed_mod
	}
	#undef mint_int
}
#define int long long
using modulo_int::fixed_modulo::mint;
int n, m, nodecnt;
vector<vector<char> > a;
vector<vector<int> > e;
unordered_map<int, int> mp;
vector<int> vis;
struct intint { // 原谅我只会这一种重载哈希的方法
	char a;
	pair<int, int> b;
	operator int() {
		return a * 1000000000000ll + b.first * 1000000 + b.second;
	}
};
bool dfs(int id, int k) {
	if (vis[id] + k == 3) {
		return true;
	}
	if (vis[id]) {
		return false;
	}
	vis[id] = k;
	for (int i : e[id]) {
		if (dfs(i, 3 - k)) {
			return true;
		}
	}
	return false;
}
void add(int a, int b) {
	e[a].push_back(b);
	e[b].push_back(a);
}
int getid(char a, int i, int j) {
	if (a == 'r') {
		return getid('l', i, j + 1);
	}
	if (a == 'd') {
		return getid('u', i + 1, j);
	}
	if (mp.count(intint{a, {i, j}})) {
		return mp[intint{a, {i, j}}];
	}
	else {
		return mp[intint{a, {i, j}}] = ++nodecnt;
	}
}
int getid2(char a, int i, int j) {
	cout << "getid(" << a << ',' << i << ',' << j << ") = " << getid(a, i, j) << endl;
	return getid(a, i, j);
}
signed main() {
	multiple_cases(T) {
		int n, m;
		cin >> n >> m;
		nodecnt = 0;
		e = vector<vector<int> >(n * m * 5);
		vis = vector<int>(n * m * 5);
		mp.clear();
		a = vector<vector<char> >(n + 10, vector<char>(m + 10));
		for (int i = 1; i <= n; i++) {
			for (int j = 1; j <= m; j++) {
				cin >> a[i][j];
			}
		}
		for (int i = 1; i <= n; i++) {
			for (int j = 1; j <= m; j++) {
				if (a[i][j] == 'A') {
					add(getid('u', i, j), getid('d', i, j));
					add(getid('l', i, j), getid('r', i, j));
				}
				if (a[i][j] == 'B') {
					add(getid('u', i, j), getid('l', i, j));
					add(getid('d', i, j), getid('l', i, j));
					add(getid('u', i, j), getid('r', i, j));
				}
			}
		}
		for (int i = 1; i <= n; i++) {
			int curt = ++nodecnt;
			add(curt, getid('l', i, 1));
			add(curt, getid('r', i, m));
		}
		for (int i = 1; i <= m; i++) {
			int curt = ++nodecnt;
			add(curt, getid('u', 1, i));
			add(curt, getid('d', n, i));
		}
		mint ans = 1;
		bool flag = 1;
		for (int i = 1; i <= nodecnt; i++) {
			if (vis[i] == 0) {
				if (dfs(i, 1)) {
					flag = false;
					break;
				}
				ans *= mint(2);
			}
		}
		cout << (flag ? ans : mint(0)) << endl;
	}
	return 0;
}
```

---

### 题解 2：题解：AT_arc196_b [ARC196B] Torus Loop

- 作者：WuMin4（UID 766913）
- 发布时间：2025-04-07 15:03
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/oubkdhwa

## [[ARC196B] Torus Loop](https://atcoder.jp/contests/arc196/tasks/arc196_b)

## 题意

有一个 $H\times W$ 的网格，每个格子为以下两种类型的瓷砖之一：

```txt
类型A    类型B
.--.--.  .--.--.
|   \ |  |  |  |
.    \.  .  |  .
|     |  |  |  |
.--.--.  .--.--.
```

瓷砖可以自由旋转，问将网格视为一个环面（将网格无限拼接）时，所有瓷砖上的线均无断点的方案数有几种。

## 思路

我们不考虑瓷砖旋转的状态，而是考虑瓷砖边上的中点状态，即是否有线段连接中点。

可以发现，对于类型 $A$ 的瓷砖，若一边的中点被选择，则它所对的边的中点一定不会被选择。对于类型 $B$ 的瓷砖，若一边的中点被选择，则它所对的边的中点一定会被选择，且剩下两条边的中点一定不会被选择。反之同理。

于是我们将边上中点类似 2-SAT 分成选或不选两种状态，并根据限制使用并查集合并。

若一个中点的两种状态出现在同一连通块中，则表示不存在合法状态。否则对于每个连通块都会有对应连通块的状态，即两个连通块只能选择一个。

设连通块数量为 $cnt$，则答案为 $2^{\frac{cnt}{2}}$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
int T,h,w,f[4000005],ans;
bool vis[4000005];
string mp[1000005];
int t1(int x,int y,int z){return 2*h*w*z+x*w+y;}//瓷砖(x,y)左边的中点，选择状态为z
int t2(int x,int y,int z){return 2*h*w*z+h*w+x*w+y;}//瓷砖(x,y)上面的中点，选择状态为z
int fpow(long long x,long long y,long long p){
	long long res=1,t=x;
	while(y){
		if(y&1) res=(res*t)%p;
		t=(t*t)%p,y>>=1;
	}
	return res;
}
int find(int x){
	if(f[x]!=x) f[x]=find(f[x]);
	return f[x];
}
void uni(int x,int y){
	int p1=find(x),p2=find(y);
	if(p1!=p2) f[p1]=p2;
}
signed main() {
	cin>>T;
	while(T--){
		cin>>h>>w;
		ans=0;
		for(int i=0;i<4*h*w;i++)
			f[i]=i,vis[i]=0;
		for(int i=0;i<h;i++) cin>>mp[i];
		for(int i=0;i<h;i++){
			for(int j=0;j<w;j++){
				for(int s=0;s<=1;s++){
					if(mp[i][j]=='B') uni(t1(i,j,s),t2(i,j,s^1));
					uni(t1(i,j,s),t1(i,(j+1)%w,s^(mp[i][j]=='A')));
					uni(t2(i,j,s),t2((i+1)%h,j,s^(mp[i][j]=='A')));//注意网格为环面，需要取模
				}
			}
		}
		bool can=true;
		for(int i=0;i<h;i++){
			for(int j=0;j<w;j++){
				if(find(t1(i,j,0))==find(t1(i,j,1))||find(t2(i,j,0))==find(t2(i,j,1))){
					can=false;
					break;
				}
			}
		}
		for(int i=0;i<4*h*w;i++)
			if(!vis[find(i)]) vis[find(i)]=true,ans++;
		if(!can) cout<<0<<endl;
		else cout<<fpow(2,ans/2,998244353)<<endl;
	}
	return 0; 
}
```

---

### 题解 3：AT_arc196_b [ARC196B] Torus Loop

- 作者：StayAlone（UID 409236）
- 发布时间：2025-04-10 19:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ydxxav9q

### 题意

每个方块可以旋转，要求最终将其视为环状后，线段首尾相连。求方案数。

### 思路

很灵活的思路。

将小正方形的棱看作点，共 $2nm$ 个点。考虑两种方块对点的限制。

若线段的端点落在某条棱上，视这条棱为黑色，否则为白色。

- 若为类型 A，无论怎样旋转，上下两条棱的颜色相异，左右两条棱的颜色相异。

- 若为类型 B，无论怎样旋转，上下两条棱的颜色相同，左右两条棱的颜色相同，相邻棱的颜色相异。

手玩发现，上述条件是充分必要条件。注意图形是环状，所以最右侧与最左侧的棱要求颜色相同，最下侧和最下侧的棱同理。

于是扩展域并查集。最终答案就是 $2$ 的连通块数量次方。时间复杂度 $\mathcal O(nm\cdot \alpha)$。

```cpp
int n, m, pa[MAXN << 2]; string s[MAXN];
const int mod = 998244353;

il int fpa(int x) {
    return x ^ pa[x] ? pa[x] = fpa(pa[x]) : x;
}

il void merge(int x, int y) {
    x = fpa(x); y = fpa(y);
    pa[y] = x;
}

il int id(int x, int y) {
    return x * m + y;
}

il void solve() {
    read(n, m);
    rep1(i, 0, n - 1) cin >> s[i];
    const int P = 2 * n * m;
    rep1(i, 0, P * 2 - 1) pa[i] = i;
    rep1(i, 0, n - 1) rep1(j, 0, m - 1) {
        int u = id(2 * i, j), d = id((2 * i + 2) % (n << 1), j), l = id(2 * i + 1, j), r = id(2 * i + 1, (j + 1) % m);
        if (s[i][j] == 'A') merge(u, d + P), merge(u + P, d), merge(l, r + P), merge(l + P, r);
        else merge(u, d), merge(u + P, d + P), merge(l, r), merge(l + P, r + P), merge(u, l + P), merge(u + P, l);
    } int ans = 1;
    rep1(i, 0, P - 1) if (fpa(i) == fpa(i + P)) return puts("0"), void();
    rep1(i, 0, P - 1) (ans <<= fpa(i) == i) %= mod;
    printf("%d\n", ans);
}

int main() {
    for (int T = read(); T--; ) solve();
    return 0;
}
```

---

### 题解 4：ARC196B 题解

- 作者：lmh_qwq（UID 369782）
- 发布时间：2025-04-09 10:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/75pci04u

题面比较不太像人话，先翻译一下：就是每一格都可以任意旋转，然后将平面最左边和最右边黏在一起，顶上和底下黏在一起形成一个甜甜圈的形状，需要保证这个曲面上的红色路径全部成环。

`B` 类型的线段是简单的，它只有两种状态，这两种状态显然互斥。而 `A` 类型的线段的横向和纵向的连边是独立的，可以视为在左右两边中选一边，然后在上下两边中选一边，在它们的中点之间连线。

这样我们就把“任意旋转”转化成了“每次在两种可能的形态当中选择一种”，后者就是 `2-SAT` 问题。

考虑一条边两侧的线段，如果一条线段经过这条边而另一条不经过则矛盾；同时如果一个格子内的两种互斥状态同时选择就矛盾了。

直接用带权并查集维护即可，最后的答案就是 $2^{k}$，其中 $k$ 为连通块个数。

```cpp
/*
A:
 0 
2 3
 1 
B:
 0 
1 1
 0 
*/
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const ll N=1000007,MOD=998244353,inv2=499122177;
ll T,n,m,ans,nV,X[N],Y[N],a[N],ID[N][4],fa[N<<2],dis[N<<2];
char s[N];
ll id(ll x,ll y){return (x-1)*m+y;}
int getfa(int x){
	if (fa[x]==x) return x;
	int t=getfa(fa[x]);
	dis[x]^=dis[fa[x]];
	return fa[x]=t;
}
ll newnode(){dis[++nV]=0;fa[nV]=nV;return nV;}
bool merge(int x,int y){
	int d=1;
	getfa(x);getfa(y);
	d^=dis[x]^dis[y];
	x=fa[x];y=fa[y];
	if (x==y) return d;
	dis[x]=d;fa[x]=y;
	return 0;
}
ll solve(){
	ans=1;
	for (int i=1;i<=n;++i) for (int j=1;j<=m;++j){
		ll x=id(i,j),y=id(i,j%m+1);
		if (merge(ID[x][(a[x]<<1)+1],ID[y][a[y]*3])) return 0;
		if (merge(ID[x][a[x]<<1],ID[y][a[y]+1])) return 0;
	}
	for (int i=1;i<=n;++i) for (int j=1;j<=m;++j){
		ll x=id(i,j),y=id(i%n+1,j);
		if (merge(ID[x][a[x]],ID[y][1])) return 0;
		if (merge(ID[x][1-a[x]],ID[y][0])) return 0;
	}
	for (int i=2;i<=nV;++i) if (fa[i]==i) (ans*=2)%=MOD;
	return ans;
}
int main(){
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	cin>>T;
	while(T--){
		cin>>n>>m;fa[nV=1]=1;
		for (int now=0,i=1;i<=n;++i){
			cin>>(s+1);
			for (int j=1;j<=m;++j){
				a[++now]=(s[j]=='A');
				X[now]=i;Y[now]=j;
				for (int k=0;k<=a[now];++k){
					ID[now][k<<1]=newnode();
					ID[now][k<<1|1]=newnode();
					merge(nV-1,nV);
				}
			}
		}
		cout<<solve()<<'\n';
	}
	return 0;
}
```

---

