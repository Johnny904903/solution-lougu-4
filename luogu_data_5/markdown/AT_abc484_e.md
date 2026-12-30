# AT_abc484_e [ABC484E] Subsegment Sum Finder

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 树状数组, 离散化, 前缀和, 扫描线
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc484_e

## 题目描述

给定一个长度为 $N$ 的序列 $A=(A_1,A_2,\cdots,A_N)$

统计有多少对 $(x,y)$ 满足 $1 \le x \le y \le N$ 且 $L \le \sum_{i=x}^{y} A_i \le R$。

## 输入格式

第一行 $3$ 个整数 $N,L,R$。

第二行 $N$ 个整数 $A_1,A_2,\cdots,A_N$。

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
5 -2 3
3 -1 -4 -1 5
```

### 样例输出 #1

```text
8
```

### 样例输入 #2

```text
6 0 0
0 0 0 0 0 0
```

### 样例输出 #2

```text
21
```

### 样例输入 #3

```text
10 -126566 92319
11087 76694 -94782 -28589 -77903 -75549 31253 60353 -69062 -49587
```

### 样例输出 #3

```text
34
```

## 提示

### 样例 1 解释

有 $8$ 对符合要求的 $(x,y)$：$(1,1),(1,2),(1,3),(1,5),(2,2),(2,5),(3,5),(4,4)$。

### 样例 2 解释

可以有 $L=R$。

### 数据范围

- $ 1 \le N \le 3 \times 10^5 $
- $ -10^{18} \le L \le R \le 10^{18} $
- $ -10^{12} \le A_i \le 10^{12} $

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_abc484_e [ABC484E] Subsegment Sum Finder

- 作者：humingyang2（UID 1286999）
- 发布时间：2026-11-16 09:58
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/02vqvdl4

## 思路
既然都说总和了，肯定是前缀和。  
设 $s[i]$ 为位置 $i$ 的前缀和，则根据题意可知合法区间为  
$
\begin{cases}
s[r]-s[l-1] \ge L\\
s[r]-s[l-1] \le R
\end{cases}
$  
我们枚举一个区间右起点 $r$ ， $L,R$ 为定值，给原式移项得  
$
\begin{cases}
s[r]-L \ge s[l-1]\\
s[r]-R \le s[l-1]
\end{cases}
$   
这时合法左端点的取值就变成了一个区间，可以用线段树与树状数组维护，这道题就做完了。
## ACcode
:::success[ACcode]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl "\n"
using namespace std;
char buf[1<<21],*p1=buf,*p2=buf;
int getc(){
	return p1==p2&&(p2=(p1=buf)+fread(buf,1,1<<21,stdin),p1==p2)?EOF:*p1++;
}
void read(int &x) {
    x=0;char ch=getc();
    while(ch<'0'||ch>'9')ch=getc();
    while(ch>='0'&&ch<='9')x=x*10+ch-48,ch=getc();
}
void write(int x){
	if(x<0){
		putchar('-');
		x=-x;
	}
	if(x>9)write(x/10);
	putchar(x%10+'0');
}
int n,l,r,m,da,p=0,a[300005],b[9000009],c[9000009];
void add(int x,int y){
	for(int i=x;i<=m;i+=(i&(-i)))c[i]+=y;
}
int ask(int x){
	int ans=0;
	for(int i=x;i>0;i-=(i&(-i))){
		ans+=c[i];
	}
	return ans;
}
void solve(){
	cin>>n>>l>>r;
	b[1]=0;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		a[i]+=a[i-1];
		b[i+1]=a[i];
		b[i+n+1]=a[i]-l;
		b[i+n*2+1]=a[i]-r;
	}
	sort(b+1,b+1+1+n*3);
	m=unique(b,b+1+1+n*3)-b;
	add(lower_bound(b+1,b+1+m,0)-b,1);
	for(int i=1;i<=n;i++){
		da+=ask(lower_bound(b+1,b+1+m,a[i]-l)-b)-ask(lower_bound(b+1,b+1+m,a[i]-r)-b-1);
		add(lower_bound(b+1,b+1+m,a[i])-b,1);
	}
	cout<<da<<endl;
}
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	solve();
	return 0;
}

```

:::

---

### 题解 2：题解：AT_abc484_e [ABC484E] Subsegment Sum Finder

- 作者：green_peach（UID 1982383）
- 发布时间：2026-11-16 15:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cdbrrtri

赛时爽切，兴奋的来写篇题解。
# 解题过程
## 读题
好像没啥好说的，略过。
## 思路
考虑前缀和求区间和，设左端点为 $l$，右端点为 $r$，前缀和数组为 $s$。如果这段区间和满足条件，则有：
$$
L \le s_r - s_{l - 1} \le R
$$
变形得：
$$
s_r - R \le s_{l - 1} \le s_r - L
$$
这样我们枚举 $r$， 然后对值域开计数桶，计算一个区间内的总和（满足条件数量）即可。由于计数桶需要支持单点修改，我们需要使用树状数组。\
但问题是，值域太大了，树状数组开不了。
这时我们发现，虽然值域大，但不同的数的数量很小，所以可以考虑一个类似离散化的操作，给所有数都赋予一个对应的值，然后再开树状数组。查询的时候因为有单调性，我们可以考虑二分。这样时间复杂度就是 $O(n \log n)$ 的，常数也不会很大，非常可以通过。
# 代码
注意开 long long 和数组大小（不要套板子忘改了）！
:::success[code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;

int n;
long long l, r, a[300010];
long long s[300010];
long long c[300010], cnt;
struct FT {
    long long arr[300010];
    int lowbit(int x) {
		return x & (-x);
	}
    void modify(int x, long long y) {
        for (; x <= cnt; x += lowbit(x))
            arr[x] += y;
    }
    long long query(int x) {
        long long res = 0;
        for (; x; x -= lowbit(x))
            res += arr[x];
        return res;
    }
} f;

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin >> n >> l >> r;
	for (int i = 1; i <= n; i++)
		cin >> a[i], s[i] = s[i - 1] + a[i];
	vector<long long> v;
	for (int i = 1; i <= n; i++)
		v.push_back(s[i]);
	v.push_back(0);
	sort(v.begin(), v.end());
	v.erase(unique(v.begin(), v.end()), v.end());
	for (auto x : v)
		c[++cnt] = x;
	for (int i = 1; i <= cnt; i++)
		if (c[i] == 0) {
			f.modify(i, 1);
			break;
		}
	long long ans = 0;
	for (int i = 1; i <= n; i++) {
		long long ll = s[i] - r, rr = s[i] - l;
		int L = 0, R = cnt + 1;
		for (; L + 1 < R; ) {
			int M = (L + R) >> 1;
			if (c[M] < ll)
				L = M;
			else
				R = M;
		}
		int L2 = 0, R2 = cnt + 1;
		for (; L2 + 1 < R2; ) {
			int M = (L2 + R2) >> 1;
			if (c[M] <= rr)
				L2 = M;
			else
				R2 = M;
		}
		ans += f.query(L2) - f.query(R - 1);
		L = 0, R = cnt + 1;
		for (; L + 1 < R; ) {
			int M = (L + R) >> 1;
			if (c[M] <= s[i])
				L = M;
			else
				R = M;
		}
		f.modify(L, 1);
	}
	cout << ans << "\n";
}
```
:::
[AC记录](https://atcoder.jp/contests/abc484/submissions/80857067)\
完结撒花！
# 后记
有哪里没讲清楚，在评论区评论吧！

---

### 题解 3：The Last ABC E

- 作者：_Weslie_（UID 511959）
- 发布时间：2026-11-16 16:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3d19vyog

考虑 $a_i\ge 0$ 这个问题怎么做。

首先把 $sum\in [l,r]$ 拆成 $[0,l-1]$ 和 $[0,r]$ 两部分。可以维护一个双指针。不过我们这里讲一个更有启发性的做法：

假设要求区间和 $\le x$，那么有

$$sum_r-sum_l \le x$$

变形：

$$sum_l\ge sum_r-x$$

可以把 $r$ 之前的 $sum$ 全都扔进一个树状数组里维护。

然后你发现 $a_i<0$ 时这个东西仍然成立，所以我们就把 $sum$ 扔进一个树状数组，每次查询 $\ge sum_r-x$ 的 $sum$ 个数即可。

问题：$sum_i\le 10^{18}$，无法开值域树状数组。

于是考虑离散化，给 $sum_i$ 离散化完了在离散化完了之后的数组上建值域树状数组即可。这样的话，要求 $\ge sum_r-x$ 的限制满足的时候需要一个 `lower_bound`。

复杂度：$O(n\log n)$。

::::success[Code]

```
#include <bits/stdc++.h>
using namespace std;
const int N = 600005;
#define ll long long
int n;ll a[N];
ll sum[N],c[N];
ll b[N];
struct bittree
{
    ll tr[N];
    void init(){
        memset(tr,0,sizeof tr);
    }
    int lowbit(int x)
    {
        return x & (-x);
    }
    void update(int now, int x)
    {
        while (now < N)
        {
            tr[now] += x;
            now += lowbit(now);
        }
    }
    ll query(int now)
    {
        if(now<0)return 0;
        ll res = 0;
        while (now)
        {
            res += tr[now];
            now -= lowbit(now);
        }
        return res;
    }
}tr; 
int len;
ll solve(ll t){
    ll ans=0;
    tr.init();
    int P=lower_bound(b+1,b+len+1,0)-b;
    tr.update(P,1);
    for(int i=1;i<=n;i++){
        ll x=sum[i]-t;
        int pos=lower_bound(b+1,b+len+1,x)-b;
        ans+=i-tr.query(pos-1);
        tr.update(c[i],1);
    }
    return ans;
}
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n;
    ll l, r;
    cin >> l >> r;
    for (int i = 1; i <= n; i++)
    {
        cin >> a[i];
        sum[i] = sum[i - 1] + a[i];
        b[i] = sum[i];
    }
    b[n+1]=0;
    sort(b + 1, b + n + 2);
    len = unique(b + 1, b + n + 2) - b - 1;
    for (int i = 1; i <= n; i++)
    {
        c[i] = lower_bound(b + 1, b + len + 1, sum[i]) - b;
    }
    cout<<solve(r)-solve(l-1)<<'\n';
}
```

::::

本文全部为人工生成，相关代码为 VS Code 格式化所致，非 AI 代码。

---

### 题解 4：题解：AT_abc484_e [ABC484E] Subsegment Sum Finder

- 作者：yuxuant（UID 1594117）
- 发布时间：2026-11-15 08:13
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ms22hsfe

## Subsegment Sum Finder 题解

### 前言

场切[这道题](https://www.luogu.com.cn/problem/AT_abc484_e)~~因为我做过~~，个人感觉比 d 题要简单。

### 题意

给定 $n$ 个数，问区间和在 $L$ 到 $R$ 之间的区间有多少个。

### 思路

分治（好像叫 cdq）。

考虑分治时跨过 $mid$ 的区间。\
用前缀和。$L\le s_i-s_j\le R$。\
右端点 $j$ 从 $mid+1$ 到 $r$。\
接下来用双指针。\
$i_1$ 为最小的使得 $s_i-s_j\ge L$ 的 $i$，$i_2$ 为最小的使得 $s_i-s_j>R$ 的 $i$。\
答案在这个时候增加 $i_1-i_2$ 就行了（差越大，左端点越靠前，不要搞反了）。

### 代码

注意前缀和一定从零开始。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,L,R,ans,a[300005],s[300005],t[300005];
void cdq(int l,int r)
{
    if(l==r) return;
    int mid=(l+r)/2;
    cdq(l,mid),cdq(mid+1,r);
    for(int i1=l,i2=l,j=mid+1;j<=r;j++)
    {
        while(i1<=mid&&s[j]-s[i1]>=L) i1++;
        while(i2<=mid&&s[j]-s[i2]>R) i2++;
        ans+=i1-i2;
    }
    inplace_merge(s+l,s+mid+1,s+r+1);//STL，时间复杂度更优
}
signed main()
{
    scanf("%d%lld%lld",&n,&L,&R);
    for(int i=1;i<=n;i++) scanf("%lld",&a[i]),s[i]=s[i-1]+a[i];
    cdq(0,n);
    printf("%lld\n",ans);
    return 0;
}
```

---

### 题解 5：[ABC484E] Subsegment Sum Finder

- 作者：EasonCyx（UID 684354）
- 发布时间：2026-11-14 21:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r1gl2xc4

# 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_abc484_e)

## 思路

为啥就我一个人写了个分治。

首先由于未知原因我的第一反应是分治。  
然后对于每一个区间 $[l,r]$，记录这个区间的前缀和。  
合并两个区间时，讨论一下，如果左右端点在同一个区间里面，则贡献就是之前的两个区间的贡献。  
如果不在同一个区间里面，枚举左端点，此时左边的区间的数被固定下来了，所以右边区间中的数的和就在一个区间内。  
将右边前缀和序列排序之后二分查找，显然可以算出右端点个数，然后加起来就好了。

时间复杂度 $\operatorname{O}(n \log^2 n)$。

## AC Code

```cpp
#include <bits/stdc++.h>
#define int long long
#define endl "\n"
using namespace std;
inline int read()
{
	int x = 0,p = 1;
	char c = getchar();
	while(c > '9' || c < '0')	p = c == '-' ? -1 : 1,c = getchar();
	while(c >= '0' && c <= '9')	x = (x << 1) + (x << 3) + (c ^ 48),c = getchar();
	return p * x;
}
inline void write(char x) { putchar(x); }
inline void write(const char* s) { int len = strlen(s); for(int i = 0;i < len;i++) putchar(s[i]); }
template<typename _Tp> inline void _write(_Tp x) { if(x > 9) _write(x / 10); putchar(x % 10 | 48); }
template<typename _Tp> inline void write(_Tp x) { if(x < 0) putchar('-'),x = -x; _write(x); }
template<typename _Tp> inline void writeln(_Tp x) { write(x); puts(""); }
template<typename... Args> inline void write(Args... args) { int tmp[] = {(write(args),0)... }; }
template<typename... Args> inline void writeln(Args... args) { int tmp[] = {(write(args),0)... }; puts(""); }
const int N = 3e5 + 10;
int n,L,R,a[N],ans = 0;
inline void solve(int l,int r,vector<int>& sum)
{
	if(l == r)
	{
		if(a[l] >= L && a[l] <= R)	ans++;
		sum = {0,a[l]};
		return;
	}
	vector<int> v1,v2; int mid = l + r >> 1;
	solve(l,mid,v1); solve(mid + 1,r,v2);
	// s(ll,rr) = v1[mid-l+1] + v2[rr-mid] - v1[ll-l]
	// L-v1[mid-l+1] <= v2[rr-mid] - v1[ll-l] <= R-v1[mid-l+1]
	vector<int> t = v2; sort(t.begin() + 1,t.end());
	auto count = [&](int mn,int mx) -> int { return upper_bound(t.begin() + 1,t.end(),mx) - upper_bound(t.begin() + 1,t.end(),mn - 1); };
	int cnt = 0;
	for(int ll = l;ll <= mid;ll++)
		cnt += count(L - v1[mid - l + 1] + v1[ll - l],R - v1[mid - l + 1] + v1[ll - l]);
	ans += cnt;
	vector<int> v = v1;
	for(int i = 1;i < v2.size();i++)	v.push_back(v[v1.size() - 1] + v2[i]);
	sum = v;
}
signed main()
{
	n = read(); L = read(); R = read();
	for(int i = 1;i <= n;i++)	a[i] = read();
	vector<int> v; solve(1,n,v);
	writeln(ans);
	return 0;
}
```

[Atcoder 提交记录](https://atcoder.jp/contests/abc484/submissions/80834432)

---

### 题解 6：题解：AT_abc484_e [ABC484E] Subsegment Sum Finder

- 作者：miller2014（UID 1490150）
- 发布时间：2026-11-16 12:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jpq6r09j

设 $p_i=\sum\limits_{j=1}^ia_j,p_0=0$，则原题条件转化为：
$$
L \le p_r-p_{l-1} \le R \\
$$
即
$$
p_r-R \le p_{l-1} \le p_r-L
$$
先将所有 $p_i-R, p_i, p_i-L$ 离散化（$0\le i\le n$），遍历 $0\le i\le n$，权值树状数组统计有多少个 $p_j$ 满足
$$
p_i-R \le p_j \le p_i-L
$$
累加答案，并记录 $p_i$。

::::info[代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=3e5+5;
struct TA
{
    int c[N*3],n;//注意大小！
    void insert(int x){while(x<=n)c[x]++,x+=(x&(-x));}
    int query(int x){int w=0;while(x)w+=c[x],x-=(x&(-x));return w;}
}A;//树状数组
int n,l,r,ans,tot,a[N],b[N*3],p[N];
signed main()
{
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n>>l>>r;
    for(int i=1;i<=n;i++)
    {
        cin>>a[i];
        p[i]=p[i-1]+a[i],b[++tot]=p[i],b[++tot]=p[i]-l,b[++tot]=p[i]-r;//b 是离散化数组
    }
    b[++tot]=0,b[++tot]=-l,b[++tot]=-r;//p_0 也算上
    sort(b+1,b+1+tot);
    int cnt=unique(b+1,b+1+tot)-b-1;A.n=cnt;//离散化
    A.insert(lower_bound(b+1,b+1+cnt,0)-b);//加入 p_0
    for(int i=1;i<=n;i++)
    {
        ans+=A.query(lower_bound(b+1,b+1+cnt,p[i]-l)-b)/*右端点*/-A.query(lower_bound(b+1,b+1+cnt,p[i]-r)-b-1)/*左端点 -1*/;//求有多少个 p_j 在 [p_i-R,p_i-L] 内
        A.insert(lower_bound(b+1,b+1+cnt,p[i])-b);//记录 p_i
    }
    cout<<ans;
    return 0;
}
```
::::

---

### 题解 7：题解：AT_abc484_e [ABC484E] Subsegment Sum Finder

- 作者：NightHeart（UID 1530650）
- 发布时间：2026-11-16 11:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fjtxe3xe

在比赛结束后才交上正确代码。

给一个序列，求有多少个区间的总和在 $L$ 和 $R$ 之间。

那这很简单了，前缀和嘛。

数据范围有点大啊，离散化。

考虑到数据范围，所以这题要用树状数组维护前缀和。

设 $S_k = \sum_{i=1}^{k}A_i$，这道题要求的是对每个右端点 $k$，统计下标 $j<k$ 且满足 $S_k-R\le S_j\le S_k-L$ 的前缀和 $S_j$ 的个数。

推到这里，就很明显是用树状数组。

:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
long long s[300005];
long long t[300005];
int n;
long long l,r;
int tr[300005];
int Lowbit(int x){return x&(-x);}
void Update(int x){for(;x<=n;x+=Lowbit(x))tr[x]++;}
long long Query(int x){long long ans=0;for(;x>=1;x-=Lowbit(x))ans+=tr[x];return ans;}
long long ans;
int main(){
  cin>>n>>l>>r;
  for(int i=1;i<=n;i++){
    long long a;
    cin>>a;
    s[i]=s[i-1]+a;
    t[i]=s[i];
  }
  sort(t+1,t+1+n);
  int len=unique(t+1,t+1+n)-t-1;
  for(int i=1;i<=n;i++){
    int as=lower_bound(t+1,t+1+len,s[i])-t;
    int le=lower_bound(t+1,t+1+len,s[i]-r)-t;
    int ri=upper_bound(t+1,t+1+len,s[i]-l)-t-1;
    ans+=Query(ri)-Query(le-1);
    if(l<=s[i]&&s[i]<=r) ans++;
    Update(as);
  }
  cout<<ans;
}

```
:::

可惜没交上去。

---

### 题解 8：题解：AT_abc484_e [ABC484E] Subsegment Sum Finder

- 作者：hydk2012（UID 1419936）
- 发布时间：2026-11-16 15:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ydfl6ltl

### 思路

首先答案可以拆解为和不大于 $R$ 的子段个数减去和不大于 $L$ 的子段个数。

注意到 $a_i$ 比较大，先对于前缀和数组进行离散化。

然后发现这个本质就是求 $sum_j-sum_{i-1}\le x$ 的个数。移项得 $sum_j-x\le sum_{i-1}$。

发现这个东西可以直接用一个树状数组进行维护，做完了。

### Code：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m,l,r,a[300005],t[300005],ans;
vector<int> sum,num;
int lowbit(int x)
{
	return x&(-x);
}
void add(int x)
{
	for(int i=x;i<=m;i+=lowbit(i)) t[i]++;
}
int query(int x)
{
	int ret=0;
	for(int i=x;i>=1;i-=lowbit(i)) ret+=t[i];
	return ret;
}
signed main()
{
	cin>>n>>l>>r;
	int now=0;
	sum.push_back(0);
	num.push_back(0);
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		now+=a[i];
		sum.push_back(now);
		num.push_back(now);
	}
	sort(num.begin(),num.end());
	num.erase(unique(num.begin(),num.end()),num.end());
	m=num.size();
	for(int i=0;i<=n;i++)
	{
		int L=lower_bound(num.begin(),num.end(),sum[i]-r)-num.begin();
		int R=upper_bound(num.begin(),num.end(),sum[i]-l)-num.begin(); 
		ans+=(query(R)-query(L));
		int pos=lower_bound(num.begin(),num.end(),sum[i])-num.begin()+1;
		add(pos);
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 9：题解：AT_abc484_e [ABC484E] Subsegment Sum Finder

- 作者：huizhuyan（UID 1863058）
- 发布时间：2026-11-16 15:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tuubramo

# 题解（发现没有线段树的题解）
## 题意简述
给定长度为 $N$ 的序列 $A$，求**非空连续子数组**的数量，满足子数组总和在 $[L,R]$ 区间内。
不同位置取出的子数组就算数值相同也要分开计数。

## 思路
设前缀和 $pre_0=0,\ pre_i=A_1+A_2+\dots+A_i$。
子数组 $[j+1,i]$ 的和等于 $pre_i-pre_j$。
我们要求：
$$L \le pre_i-pre_j \le R$$
移项变形：
$$pre_i-R \le pre_j \le pre_i-L$$
其中 $0\le j < i$。

问题转化：遍历 $i$，统计前面已经插入的 $pre_j$ 落在区间 $[pre_i-R,\ pre_i-L]$ 的数量，累加答案。

因为前缀和可以是很大的正负整数，无法直接作为线段树下标，需要**离散化**。
把所有需要用到的值：$pre_i,\ pre_i-L,\ pre_i-R,\ pre_0=0$ 全部收集，排序去重，映射成离散后的编号。

用**线段树**维护值域内数字出现次数：
1. 初始先插入 $pre_0=0$；
2. 枚举 $i$，查询区间 $[pre_i-R,\ pre_i-L]$ 内的数的个数，加到答案；
3. 将 $pre_i$ 插入线段树；

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define space putchar(' ')
#define endl putchar('\n')
const int INF=0x3f3f3f3f3f3f3f3f;
const int N=9e5+10;

inline int read() {
	int x=0,f=1;
	char ch=getchar();
	while(ch<'0'||ch>'9') {
		if(ch=='-') f=-1;
		ch=getchar();
	}
	while(ch>='0'&&ch<='9') {
		x=x*10+ch-'0';
		ch=getchar();
	}
	return x*f;
}

inline void write(int x) {
	if(x<0) putchar('-'),x=-x;
	if(x>9) write(x/10);
	putchar(x%10+'0');
}

int n,l,r,pre[N],tot;
int sorted[N];
int tree[N<<2];

void up(int i) {
	tree[i]=tree[i<<1]+tree[i<<1|1];
}

void add(int jobl,int l,int r,int i) {
	if(l==r) {
		tree[i]++;
		return;
	}
	int mid=(l+r)>>1;
	if(jobl<=mid) add(jobl,l,mid,i<<1);
	else add(jobl,mid+1,r,i<<1|1);
	up(i);
}

int find(int x) {
	return lower_bound(sorted+1,sorted+tot+1,x)-sorted;
}

int query(int jobl,int jobr,int l,int r,int i) {
	if(jobl<=l&&r<=jobr) return tree[i];
	int mid=(l+r)>>1;
	int ans=0;
	if(jobl<=mid) ans+=query(jobl,jobr,l,mid,i<<1);
	if(mid<jobr) ans+=query(jobl,jobr,mid+1,r,i<<1|1);
	return ans;
}

signed main() {
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	n=read(),l=read(),r=read();
	for(int i=1,x;i<=n;++i) x=read(),pre[i]=pre[i-1]+x,sorted[i*3-2]=pre[i],sorted[i*3-1]=pre[i]-l,sorted[i*3]=pre[i]-r;
	sorted[n*3+1]=0;
	sort(sorted+1,sorted+n*3+2);
	tot=unique(sorted+1,sorted+n*3+2)-(sorted+1);
	add(find(0),1,tot,1);
	int ans=0;
	for(int i=1;i<=n;++i) {
		int pos=find(pre[i]);
		int ls=find(pre[i]-r),rs=find(pre[i]-l);
		ans+=query(ls,rs,1,tot,1);
		add(pos,1,tot,1);
	}
	write(ans);
	return 0;
}
```

---

### 题解 10：题解：AT_abc484_e [ABC484E] Subsegment Sum Finder

- 作者：couil（UID 1753157）
- 发布时间：2026-11-15 13:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d9dzdc18

## [AT_abc484_e](https://www.luogu.com.cn/problem/AT_abc484_e) 题解

### [原题网址](https://atcoder.jp/contests/abc484/tasks/abc484_e)

### 前言

![](https://cdn.luogu.com.cn/upload/image_hosting/szoel2wv.webp)

### 思路分析

题面简单明了，这里给出一种十分暴力的方法。

正常暴力是计算每个区间的值，时间复杂度是 $O(n ^ 2)$，这很明显太大了，我们可以每次固定一个左端点，对这个左端点对应的所有右端点也就是所有区间同时进行计算，这样时枚举的间复杂度就降到了 $O(n)$。

但是怎么同时计算呢？我们可以先将左端点固定为 $1$，计算所有的 $(1, 1), (1, 2), \dots, (1, n)$ 的区间和（也就是 $a$ 的前缀和）。然后进行排序，用二分查找分别找到在 $L$ 和 $R$ 限制内的最小下标和最大下标，记录上答案。

随后枚举固定左端点从 $2$ 到 $n$，我们发现 $(2, 2), (2, 3), \dots, (2, n)$ 其实就是 $(1, 2) - a_1, (1, 3) - a_1, \dots, (1, n) - a_1$。所以这里进行二分查找的时候，把 $L$ 和 $R$ 加上 $a_1$ 就行。这里 $(1, 1)$ 本身就是 $a_1$，不再参与后续计算，$(2, 2), (3, 3)$ 等同理，删除即可。

### 代码实现

我使用了树状数组，非常好写，二分查找也有函数，直接根据思路写出代码就行，时间复杂度 $O(n \log n)$。

#### 赛时 [AC](https://atcoder.jp/contests/abc484/submissions/80858760) 代码

```cpp
#include <iostream>
#include <algorithm>
#define ll long long
using namespace std;
const int MAXN = 3e5 + 5;
int n;
ll L, R;
ll idx[MAXN], vals[MAXN], bit[MAXN];
int m;
inline void bit_add(int i, ll v)
{
    for(; i <= m; i += i & -i)
    {
        bit[i] += v;
    }
    return ;
}
inline ll bit_sum(int i)
{
    ll s = 0;
    for(; i > 0; i -= i & -i)
    {
        s += bit[i];
    }
    return s;
}
inline int get_id(ll x)
{
    return (int)(lower_bound(vals + 1, vals + m + 1, x) - vals);
}
int main()
{
    scanf("%d%lld%lld", &n, &L, &R);
    for(int i = 1; i <= n; i++)
    {
        ll x;
        scanf("%lld", &x);
        idx[i] = idx[i - 1] + x;
    }
    for(int i = 1; i <= n; i++)
    {
        vals[i] = idx[i];
    }
    sort(vals + 1, vals + n + 1);
    m = (int)(unique(vals + 1, vals + n + 1) - vals - 1);
    for(int i = 1; i <= n; i++)
    {
        bit_add(get_id(idx[i]), 1);
    }
    ll ans = 0;
    for(int l = 1; l <= n; l++)
    {
        ll left = idx[l - 1] + L;
        ll right = idx[l - 1] + R;
        int lid = get_id(left);
        int rid = (int)(upper_bound(vals + 1, vals + m + 1, right) - vals) - 1;
        if(lid <= rid)
        {
            ans += bit_sum(rid) - bit_sum(lid - 1);
        }
        bit_add(get_id(idx[l]), -1);
    }
    printf("%lld", ans);
    return 0;
}
```

*The End.*

---

### 题解 11：题解：AT_abc484_e [ABC484E] Subsegment Sum Finder

- 作者：xujiachang（UID 797694）
- 发布时间：2026-11-16 08:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/n0s7dw7f

[原题传送门](https://atcoder.jp/contests/abc484/tasks/abc484_e)

## Solution

首先要求区间和，就很容易想到先用前缀和（接下来记为 $sum$）先处理一下，然后考虑怎么数数。

对于每一个左端点 $i$，合法的前缀和一定是一个区间 $[L+sum_i,R+sum_i]$，那么我们就可以把这些数离散化之后丢到树状数组或者是线段树上（我用的是树状数组），然后区间查询即可，时间复杂度 $O(n\log n)$。

## ACcode

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define lowbit(x) (x&(-x))
int n,l,r;
int a[300005];
int qzh[300005];
int lsh[1000006];
int xxkan[1000006];
void ud(int wei)
{
    for(int i=wei;i<=1000006;i+=lowbit(i)) xxkan[i]++;
}
int query(int wei)
{
    int re=0;
    for(int i=wei;i;i-=lowbit(i)) re+=xxkan[i];
    return re;
}
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>n>>l>>r;
    for(int i=1;i<=n;i++) cin>>a[i],qzh[i]=qzh[i-1]+a[i];
    for(int i=1;i<=n;i++)
    {
        lsh[i*3-2]=qzh[i];
        lsh[i*3-1]=qzh[i]+l;
        lsh[i*3]=qzh[i]+r;
    }
    lsh[3*n+1]=0,lsh[3*n+2]=l,lsh[3*n+3]=r;
    sort(lsh+1,lsh+3*n+4);
    int len=unique(lsh+1,lsh+3*n+4)-lsh-1;
    int ans=0;
    ud(lower_bound(lsh+1,lsh+len+1,qzh[n])-lsh);
    for(int i=n-1;i>=0;i--)
    {
        int lll=lower_bound(lsh+1,lsh+len+1,l+qzh[i])-lsh,rrr=lower_bound(lsh+1,lsh+len+1,r+qzh[i])-lsh;
        int len1=query(rrr)-query(lll-1);
        ans+=len1;
        ud(lower_bound(lsh+1,lsh+len+1,qzh[i])-lsh);
    }
    cout<<ans;
    return 0;
}
```

---

