# AT_abc488_e [ABC488E] High Average Segments

- 难度：提高+/省选−（difficulty=4）
- 标签：二分, 树状数组, 离散化, 分治
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc488_e

## 题目描述

你有两个整数 $ N,K $ 和一个长度为 $ N $ 的整数序列  $ A=(A_1,A_2,\ldots,A_N) $。

对于每一对 $(l,r)$ 满足 $1\le l \le r \le N$，对 $A_l,A_{l+1},\ldots,A_r$ 求算术平均值，令 $X$ 为所有 $\displaystyle\frac{N(N+1)}2$ 个平均值的第 $K$ 小值。

请你求出 $X$ 的整数部分。这里，$X$ 的整数部分指最大的不超过 $X$ 的整数。

其中 $M$ 个数 $B_1,B_2,\ldots,B_M$ 的算术平均值定义为 $\displaystyle\frac{1}M\sum_{i=1}^m B_i$。

## 输入格式

第一行两个正整数 $N,K$。

第二行 $N$ 个正整数，第 $i$ 个数表示 $A_i$。

## 输出格式

一行一个整数，表示答案。

## 样例

### 样例输入 #1

```text
3 2
1 2 3
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
5 8
3 1 4 1 5
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
8 5
1 9 1 3 7 9 10 9
```

### 样例输出 #3

```text
3
```

## 提示

### 样例 1 解释

对于 $ (l,r)=(1,1),(1,2),(1,3),(2,2),(2,3),(3,3) $，$ A_l,A_{l+1},\ldots,A_r $ 的算术平均值分别为 $ \displaystyle 1,\frac32,2,2,\frac52,3 $。所以，输出其中的第 $2$ 小值 $ \displaystyle \frac32=1.5 $ 的整数部分 $1$。

### 数据范围

- $ 1\le N\le 10^5 $
- $ \displaystyle 1\le K\le \frac{N(N+1)}2 $
- $ 1\le A_i\le 10^9 $
- 输入的所有数都是整数。

## 题解（共 24 篇，已抓取 24 篇）

### 题解 1：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：lyt_tcsn（UID 1528563）
- 发布时间：2026-12-14 15:10
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/5egh4pan

赛时没切 E 题，补完题之后来写一个题解。

看到题目让我们求一个莫名其妙的整数部分而不是分数，再看到平均值，可以想到二分这个整数再算一下所有平均值的整数部分中比这个整数小的平均值的个数。这样题目就变成二分一个最大的整数，满足比它小的平均值个数小于 $k$。

直接求这个不太好求，可以定义 $b_i=a_i-mid$，其中 $mid$ 是当前二分到的平均值，如果区间 $[l,r]$ 的平均值小于 $mid$，那么就有 $\sum_{i=l}^{r} b_i<0$。对 $b$ 求一个前缀和 $pre$，就有 $pre_r-pre_{l-1}<0$，移项完就是 $pre_r<pre_{l-1}$，变成了一个逆序对的形式，于是可以离散化 $pre$ 之后用树状数组求逆序对。

然后这题就做完了。

::::info[代码]
```c++
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=100005;
int n,a[N],k,pre[N],b[N],m;
struct BIT{
	int len,c[N];
	void clear(int l){
		len=l;
		for(int i=0;i<=len;i++)c[i]=0;
	}
	void add(int i,int x){
		for(;i<=len;i+=i&-i)c[i]+=x;
	}
	int sum(int i){
		int res=0;
		for(;i;i-=i&-i)res+=c[i];
		return res;
	}
}bit;
bool check(int mid){
	b[m=1]=0;
	for(int i=1;i<=n;i++){
		pre[i]=pre[i-1]+a[i]-mid;
		b[++m]=pre[i];
	}
//	for(int i=1;i<=n;i++)cout<<pre[i]<<' ';
//	cout<<'\n';
	sort(b+1,b+m+1);
	m=unique(b+1,b+m+1)-b-1;
	for(int i=1;i<=n;i++)pre[i]=lower_bound(b+1,b+m+1,pre[i])-b;
	bit.clear(m);
	bit.add(lower_bound(b+1,b+m+1,0)-b,1);
	int cnt=0;
	for(int i=1;i<=n;i++){
		cnt+=bit.sum(m)-bit.sum(pre[i]);
		bit.add(pre[i],1); 
	}
//	cout<<mid<<' '<<cnt<<'\n';
	return cnt<k;
	// pre[r]-pre[l-1]<0
}
signed main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	int l=1,r=1e9,ans=114514;
	while(l<=r){
		int mid=(l+r)/2;
		if(check(mid))ans=mid,l=mid+1;
		else r=mid-1;
	}
	cout<<ans;
	return 0;
}
```
::::

---

### 题解 2：AT_abc488_e题解

- 作者：KaMiao_OO（UID 740956）
- 发布时间：2026-12-12 23:44
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/vvxboge0

前置芝士：前缀和、逆序对

## 问题陈述

给定长度为 $n$ 的整数序列 $A=(A_1,A_2 ,\dots,A_n)$ 。

求出所有区间的算术平均数，输出第 $k$ 大的数的整数部分。

## 解题思路

如果对每个区间暴力算，随后排序得到答案，复杂度会起飞。正难则反，我们可以二分答案，计算该答案在平均数序列的位置，从而解决问题。

考虑维护平均值小于 $t$ 的区间数 $check(t)$，则区间应符合：
$$
\begin{aligned}
\frac{\sum_{i=l}^{r}A_i}{r-l+1} &< t \\
\sum_{i=l}^{r}A_i &< (r-l+1)t \\
\sum_{i=l}^{r}(A_i-t) &< 0
\end{aligned}
$$
可以用前缀和维护 $S_x=\sum_{i=1}^{x}(A_i-t)$：
$$
\begin{aligned}
S_r-S_{l-1} &< 0 \\
S_{l-1} &> S_r \\
\end{aligned}
$$
故 $check(t)$ 的答案为前缀和数组 $S$ 中满足 $i<j$ 且 $S_i>S_j$ 的逆序对的数量。

逆序对可以用值域树状数组来维护，但是求出来的前缀和要离散化才能放进下标中。

时间复杂度：输入 $O(n)$，二分答案 $O(\log\max{A_i})$，离散化 $O(n\log n)$，树状数组逆序对 $O(n\log n)$，总复杂度 $O(n\log n\log\max{A_i})$。

## 代码

自认为马蜂优良。

```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
#define lb(x) ((-x)&(x))
using namespace std;
const int maxn=100005;
int n,k,m,a[maxn],maxa,sum[maxn],tr[maxn];
struct node{
    int x,id;
}lsh[maxn];
bool cmp(node u,node v){
    return u.x>v.x;
}
void add(int i){
    while(i<=m){
        tr[i]++;
        i+=lb(i);
    }
}
int ask(int i){
    int res=0;
    while(i){
        res+=tr[i];
        i-=lb(i);
    }
    return res;
}
int check(int t){
    int su=0;//前缀和
    for(int i=0;i<=n;i++){
        su+=(a[i]-t);
        lsh[i]={su,i};
        tr[i]=0;//清空树状数组
    }
    sort(lsh,lsh+1+n,cmp);
    //离散化，注意我是从大到小排的序
    m=0;
    for(int i=0;i<=n;i++){
        if(i==0 || lsh[i].x!=lsh[i-1].x){
            m++;
        }
        sum[lsh[i].id]=m;
    }
    
    int res=0;
    for(int i=0;i<=n;i++){
        add(sum[i]);
        res+=ask(sum[i]-1);
    }
    return res;
}
signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n>>k;
    for(int i=1;i<=n;i++){
        cin>>a[i];
        maxa=max(maxa,a[i]);
    }
    int l=1,r=maxa+1,mid,res;
    while(l<=r){
        mid=(l+r)>>1;
        int t=check(mid);
        //cout<<mid<<' '<<t<<endl;
        if(t<k){
            res=mid;
            l=mid+1;
        }
        else{
            r=mid-1;
        }
    }
    cout<<res<<endl;
    return 0;
}
```
如有错误，希望dalao们指正。

---

### 题解 3：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：Timmy1224（UID 738368）
- 发布时间：2026-12-13 11:58
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/z9d19mph

用二分和逆序对做。

可以先假设答案为 $m$，通过计算平均数小于 $m$ 的区间有多少个，比较这个数与 $k$ 进行二分 $m$ 得到答案。

那么对于某个 $m$ 怎么算区间数量呢？先列个式子。假设区间为 $l \sim r$，那么要满足
$$
\frac{\sum_{i=l}^{r} B_i}{r-l+1} < m
$$
等价于
$$
\sum_{i=l}^{r} B_i < m \times (r-l+1)
$$
展开得
$$
B_l+B_{l+1}+B_{l+2}+\dots+B_{r} < m+m+\dots+m
$$
移项
$$
(B_l-m)+(B_{l+1}-m)+(B_{l+2}-m)+ \dots + (B_{r}-m) < 0
$$
通过这个做前缀和，即 $sum_i=\sum_{j=1}^{i} B_j-m$ 。只要 $sum_r-sum_{l-1}<0$ 即 $sum_r<sum_{l-1}$ 的区间就是平均数小于 $m$ 的区间。所以只要做出前缀和，再求逆序对即可。

---

### 题解 4：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：jqQt0220（UID 678175）
- 发布时间：2026-12-14 15:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/w4n6z64s

数列平均数一定大于等于最小值，小于等于最大值。考虑二分答案再求排名。假设现在二分到 $x$，那么我们求一个 $f(x)$ 表示 $<x$ 的平均值个数，如果 $f(x)<K$ 则更新答案和左端点，否则更新右端点。

考虑如何求 $f(x)$。要使区间 $[l,r]$ 的平均值小于 $x$，即 $\dfrac{\sum_{i=l}^{r}a_i}{r-l+1}<x$，把区间长度乘过去再减回来得 $\sum_{i=l}^{r}(a_i-x)<0$。处理一个 $s_i=\sum_{j=1}^{i}(a_j-x)$，这样子式子就变成了 $s_r-s_{l-1}<0$，即 $s_{l-1}>s_r$。问题就转化为求满足 $0\le l-1<r\le n,s_{l-1}>s_r$ 的 $(l-1,r)$ 数对的数量，也就是逆序对，可以直接使用归并排序或者树状数组+离散化解决。

时间复杂度 $O(n\log V\log n)$，$V$ 是值域。

::::success[代码]
```cpp
#define ll long long
typedef pair<int,int> pii;
const int _mxn=1e5+5;
int n;
ll k,a[_mxn],s[_mxn];
inline int lowbit(int x){return x&-x;}
struct BIT
{
    ll tr[_mxn];
    void add(int x,ll k)
    {
        for(int i=x;i<_mxn;i+=lowbit(i))
            tr[i]+=k;
    }
    ll query(int r)
    {
        ll res=0;
        for(int i=r;i>0;i-=lowbit(i))
            res+=tr[i];
        return res;
    }
    void clear()
    {
        memset(tr,0,sizeof(tr));
    }
}tr;
ll count(ll x)
{
    vector<ll> tmp;
    tmp.push_back(s[0]);
    for(int i=1;i<=n;i++)
        s[i]=s[i-1]+a[i]-x,tmp.push_back(s[i]);
    sort(tmp.begin(),tmp.end());
    tmp.erase(unique(tmp.begin(),tmp.end()),tmp.end());
    map<ll,int> mp;
    for(int i=0;i<tmp.size();i++)
        mp[tmp[i]]=i+1;
    tr.clear();
    ll res=0;
    for(int i=n;i>=0;i--)
    {
        res+=tr.query(mp[s[i]]-1);
        tr.add(mp[s[i]],1);
    }
    return res;
}
int main()
{
    ___();
    cin>>n>>k;
    ll l=1e18,r=0;//二分上下界
    for(int i=1;i<=n;i++)
    {
        cin>>a[i];
        l=min(l,a[i]),r=max(r,a[i]);
    }
    ll ans=0;
    while(l<=r)
    {
        ll mid=(l+r)/2;
        if(count(mid)<k)
            l=mid+1,ans=mid;
        else
            r=mid-1;
    }
    cout<<ans<<endl;
    return 0;
}
```
::::

---

### 题解 5：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：xuan20130213（UID 1521341）
- 发布时间：2026-12-13 11:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/17jckd8h

## 题目大意

给定一个数列 $a$，求所有 $\frac {n(n+1)}{2}$ 个区间的**算术平均数**中，第 $k$ 小的整数部分。

## 解题思路

看到这种第 $k$ 小，要想一下能不能用优先队列这个好东西。

显然发现不可行，因为没法保证**单调性**。

考虑换一种思路，因为若二分一个 $x$，其显然满足**单调性**。

所以可以把此问题转化成判定 $x$ 的问题。

显然发现，若一个区间 $[l,r]$，其**算术平均数**小于 $x$，有
$$\frac {sum_r-sum_{l-1}}{r-l+1}<x$$。

转换一下，即为 $sum_r-xr<sum_{l-1}-x(l-1)$。

设 $A_i=sum_i-xi$。

所以，小于 $x$ 的区间个数即为 $A_r<A_{l-1}$ 的个数。

在每一次```check```里，使用树状数组求出个数 $cnt$，二分找出最小的 $x$，使得 $cnt\ge k$。

因为其**单调性**，所以 $x-1$ 即为 $cnt<k$ 的最大的一个数，即为答案。

复杂度 $O(N\log N\log V)$。

## 代码实现

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e5+5;
int a[N];
int s[N];int n,k;
int tree[N];
int lowbit(int x){return x&(-x);}
void update(int x){
    for(;x<=n+1;x+=lowbit(x))tree[x]++;
}
int query(int x){
    int res=0;
    for(;x>0;x-=lowbit(x))res+=tree[x];
    return res;
}

bool check(int x){
    memset(tree,0,sizeof tree);
    vector<int>A;
    vector<int>B;
    for(int i=0;i<=n;i++){
        A.push_back(s[i]-x*i);
        B.push_back(s[i]-x*i);
    }
    sort(B.begin(),B.end());
    B.erase(unique(B.begin(),B.end()),B.end());
    for(auto &i:A)i=lower_bound(B.begin(),B.end(),i)-B.begin()+1;
    int cnt=0;
    for(int i=n-1;i>=0;i--){
        update(A[i+1]);
        cnt+=query(A[i]-1);
        
    }
    return cnt>=k;
}
signed main(){
    cin>>n>>k;
    for(int i=1;i<=n;i++){
        cin>>a[i];s[i]=s[i-1]+a[i];
    }
    int l=1,r=1e9+1,ans=-1;
    while(l<=r){
        int mid=(l+r)/2;
        if(check(mid)){
            r=mid-1;
            ans=mid;
        }else l=mid+1;
    }
    cout<<ans-1;
    return 0;
}
```

---

### 题解 6：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：Bob1108（UID 981437）
- 发布时间：2026-12-13 09:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0iyoiae4

### 题意
给定一个长度为 $n$ 的序列 $a$，求出所有连续区间的算数平均值第 $k$ 小的整数部分。

### 思路
我们根据经典套路可以把这个过程转化为二分答案。我们假设现在的答案是 $m$，那么一定满足一下两个条件：

- 所有算数平均值小于 $m$ 的区间数量小于 $k$；
- 所有算数平均值小于 $m + 1$ 的区间数量大于等于 $k$。

我们发现，如果我们只计算**最大的** $m$ 满足上面的第一个条件，那么 $m$ 就是答案。

接下来考虑如何判断区间数量。

我们先列出式子：$\frac{\sum_{l \le i \le r} a_i}{r - l + 1} < m$，考虑类似 01 分数规划，把式子拆开：$\sum_{l \le i \le r} a_i - m < 0$，那么我们对于 $a_i - m$ 求前缀和，那么答案就变成 $s_r - s_{l - 1} < 0$，我们不妨令 $l$ 减一，那么我们就变成统计 $s_r - s_l < 0$ 的 $(l, r)$ 区间对数。我们发现这是类似于计算区间逆序对个数，所以我们直接使用树状数组计算即可。

总的时间复杂度是 $O(n \log n \log V)$。

### 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const int N = 1e5 + 10;
ll n, k, tot;
ll a[N], sum[N], b[N], tree[N];

int lowbit(ll x) {
	return x & -x;
}

void update(int pos) {
	while (pos <= tot) {
		tree[pos] ++;
		pos += lowbit(pos);
	}
}

ll query(int pos) {
	ll res = 0;
	while (pos) {
		res += tree[pos];
		pos -= lowbit(pos);
	}
	return res;
}

bool check(ll x) {
	tot = 0; b[++ tot] = 0;
	for (int i = 1; i <= n; i ++) {
		sum[i] = sum[i - 1] + a[i] - x;
		b[++ tot] = sum[i];
	}
	sort(b + 1, b + 1 + tot);
	tot = unique(b + 1, b + 1 + tot) - b - 1;
	ll ans = 0, cnt = 0;
	for (int i = n; i >= 0; i --) {
		int id = lower_bound(b + 1, b + 1 + tot, sum[i]) - b;
		ans += query(id - 1);
		update(id); cnt ++;
	}
	for (int i = 1; i <= tot; i ++) tree[i] = 0;
	return ans < k;
}

int main() {
	
	cin >> n >> k;
	for (int i = 1; i <= n; i ++) 
		cin >> a[i];
	ll l = 1, r = 1e9, ans = 0;
	while (l <= r) {
		ll mid = (l + r) >> 1;
		if (check(mid)) {
			ans = mid;
			l = mid + 1;
		} else 
			r = mid - 1;
	}
	cout << ans << "\n";
	
	return 0;
}
```

---

### 题解 7：High Average Segments

- 作者：Zr_Climber（UID 1031718）
- 发布时间：2026-12-12 22:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ma64v21r

记答案为 $x$，那么我们需要找到最大的 $x \le \lfloor X \rfloor$。

二分答案 $x$，它合法当且仅当所有平均数中，大于等于 $x$ 的数的个数大于等于 $p=\frac{1}{2}N(N+1)-K+1$ 个。

现记 $B_i=\sum_{j=1}^iA_j$。则条件就变为：满足 $\frac{1}{r-l+1}(B_r-B_{l-1}) \ge x$ 的 $l,r(l \le r)$ 的个数不少于 $p$ 个。

将不等式变形即得 $B_r-rx \ge B_{l-1}-(l-1)x$，两侧具有相同的形式，可记 $C_i=B_i-ix$，代入可得 $C_r \ge C_{l-1}$。

可以**想象**将点 $(i,C_i)$ 置于坐标系上，那么每次只需计算一个矩形内点的个数，树状数组即可。

[代码](https://atcoder.jp/contests/abc488/submissions/81448817)

---

### 题解 8：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：srp_Ethan（UID 1115455）
- 发布时间：2026-12-13 19:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f5x1i74h

[$\mathcal{Link}$](https://atcoder.jp/contests/abc488/tasks/abc488_e)

## 思路

第一眼看似毫无切入点，然而见到平均数想二分还是很典的。

设 $[x]$ 为 $x$ 的整数部分，则有 $[x]\le x< [x]+1$。我们二分答案 $x$。

对于平均数的整数部分小于 $x$ 的区间 $[l,r]$，我们有

$$
\frac{1}{r-l+1} \sum_{i=l}^r A_i<x+1
$$

两边同乘 $r-l+1$，得

$$
\sum_{i=l}^r A_i<(x+1)\times (r-l+1)
$$

移项，得

$$
\sum_{i=1}^r (A_i-x-1)<0
$$

其实做得多了这个式子也是能一眼瞪出来的。我们设 $B_i=A_i-x-1$，$sum_i=\sum_{j=1}^i B_j$。则

$$
sum_r-sum_{l-1}<0
$$

移项，得

$$
sum_r<sum_{l-1}
$$

所以平均数的整数部分小于 $x$ 的区间个数相当于 $B$ 数组的逆序对数。

注意，这里的 $l-1$ 可以等于 $0$。故归并排序要从 $0$ 开始，而不是 $1$。赛时爽吃 $3$ 发罚时。

## 代码

:::success[[AC](https://atcoder.jp/contests/abc488/submissions/81454122)]

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define _i128 __int128
#define oo 1000000000000000000
#define pii pair<int, int>
#define fi first
#define se second
#define for1(i, a, b) for (int i = (a); i <= (b); i++)
#define for2(i, a, b) for (int i = (a); i >= (b); i--)
#define pr(x) cout << #x << " = " << (x) << "\n"
const int N = 1e5 + 5;
int TT = 1, n, k, cnt;
int a[N], b[N], t[N];

void merge(int l, int r)
{
    if (l >= r) return;
    int mid = l + r >> 1;
    merge(l, mid), merge(mid + 1, r);
    int i = l, j = mid + 1, k = l;
    while (i <= mid && j <= r)
        if (b[i] > b[j]){
            cnt += mid - i + 1;
            t[k++] = b[j++];
        } else t[k++] = b[i++];
    while (i <= mid) t[k++] = b[i++];
    while (j <= r) t[k++] = b[j++];
    for1(i, l, r) b[i] = t[i];
}

bool check(int x)
{
    for1(i, 1, n) b[i] = a[i] - x - 1;
    b[0] = 0;
    for1(i, 1, n) b[i] += b[i - 1];
    cnt = 0;
    merge(0, n);
    return cnt < k;
}

void solve()
{
    cin >> n >> k;
    for1(i, 1, n) cin >> a[i];
    int l = 1, r = 1e9, ans = 0;
    while (l <= r){
        int mid = l + r >> 1;
        if (check(mid)) ans = mid, l = mid + 1;
        else r = mid - 1;
    }
    cout << ans + 1 << "\n";
}

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    //freopen(".in", "r", stdin);
    //freopen(".out", "w", stdout);
    //cin >> TT;
    while (TT--)
        solve();

    return 0;
}
```

:::

---

### 题解 9：题解

- 作者：Oscar32（UID 927747）
- 发布时间：2026-12-13 12:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/01sd3wwa

题意就是求 $n\times(n+1)/2$ 个区间中平均值第 $k$ 小的数的下取整。

看到平均值，第 $k$ 小，很容易想到二分答案。

对于需要 $check$ 的值 $mid$，如果他为最终的答案，那么所有平均值 $<mid+1$ 的区间个数就一定会 $\ge k$，并且 $mid$ 为最小值。

接下来问题是如何去 $check$。很容易想到，可以将每个 $a_i$ 都减去 $mid+1$，再算出有几个区间和 $< 0$ 就可以了，因为这时原数组中区间的和 < 区间长度 $\times (mid+1)$。维护前缀和，再用树状数组或归并排序算出前缀和数组中的逆序对。

代码如下。
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
#define int ll
int n,k,a[100010];
int l=1,r=1e9+1,mid,ans;
int pre[100010],arr[100010];
int c[100010];
int lowbit(int x){return (x&-x);}
void add(int x,int y){
	while(x<=1e5+5){
		c[x]+=y;
		x+=lowbit(x);
	}
}
int query(int x){
	int ret=0;
	while(x){
		ret+=c[x];
		x-=lowbit(x);
	}
	return ret;
}
int work(int mid){
	for(int i=1;i<=n;i++){
		pre[i]=pre[i-1]+a[i]-mid;
		arr[i]=pre[i];
	}
	for(int i=1;i<=1e5+5;i++) c[i]=0;
	sort(arr,arr+n+1);
	int m=unique(arr,arr+n+1)-arr;
	add(lower_bound(arr,arr+m,0)-arr+1,1);
	int ret=0;
	for(int i=1;i<=n;i++){
		int tmp=lower_bound(arr,arr+m,pre[i])-arr+1;
		ret+=query(m+1)-query(tmp);
		add(tmp,1);
	}
	return ret;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	while(l<=r){
		mid=(l+r)/2;
		if(work(mid)>=k){
			ans=mid;
			r=mid-1;
		}
		else l=mid+1;
	}
	cout<<ans-1;
	return 0;
}
```

---

### 题解 10：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：longyitongxue（UID 1145420）
- 发布时间：2026-12-13 10:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tg76wdui

题目大意：给定 $N,K$，在 $A_{1..N}$ 中，将每一对 $\left[l,r\right]\left(1\le l\le r\le N\right)$ 的平均值 $\overline{A_{l..r}}$ 扔进一个 $B$ 数组里，对 $B$ 数组排序后，求 $\left\lfloor B_K\right\rfloor$ 的值。

不难发现我们要求的值满足单调性，因此可以使用二分答案。如果我们发现我们当前猜测值 $mid$ 下，平均值 $\overline{A_{l..r}}\ge mid$ 的子区间总数 $cnt\ge \dfrac{N\cdot\left(N+1\right)}{2}-K+1$，也就是说第 $K$ 小的平均值 $\le mid$，此时说明 $mid$ 可能偏大或恰好为答案，我们将下界提升，即 $l\gets mid$；否则说明 $mid$ 偏小，将上界降低，即 $r\gets mid$。

计算 $cnt$ 的过程如下：将 $\overline{A_{l..r}}\ge mid$ 转化为 $\sum\limits_{i=l}^{r}\left(A_i-mid\right)\ge0$，令前缀和 $s_i=\sum\limits_{j=1}^{i}(A_j-mid)$，则条件等价于 $s_r\ge s_{l-1}$；将所有 $s$ 值离散化后，枚举右端点 $r$ 并用树状数组统计之前有多少个 $s_{l-1}\le s_r$（即顺序对个数），注意初始需插入 $s_0$ 且 $cnt$ 达标即可提前退出。

单次查询时间复杂度 $\mathcal O(N\log N)$，二分复杂度 $\mathcal O(\log V)$，所以本题时间复杂度 $\mathcal O(N\log N\log V)$。$1\le N\le 10^5$，值域 $V=10^9$，可以通过本题。

::::success[[![](https://cdn.luogu.com.cn/upload/image_hosting/0f1kvqpw.webp "正解")](https://atcoder.jp/contests/abc488/submissions/81459540) Code]
```cpp line-numbers
#include<bits/stdc++.h>
#define int int_fast64_t
#define lbt(x) (x&(-x))
using namespace std;
int a[int(1e5+5)],s[int(1e5+5)],id[int(1e5+5)],sum[int(1e5+5)];
int n,k;
void upd(int x,int k,int m){
  for(int i=x;i<=m;i+=lbt(i)){
    sum[i]+=k;
  }
}
int qry(int x){
  int ans=0;
  for(int i=x;i;i-=lbt(i)){
    ans+=sum[i];
  }
  return ans;
}
int32_t main(){
  ios::sync_with_stdio(false);
  cin.tie(nullptr),cout.tie(nullptr);
  cin>>n>>k;
  for(int i=1;i<=n;i++){
    cin>>a[i];
  }
  int tot=n*(n+1)>>1;
  int l=0,r=1e9+1;
  while(l+1<r){
    int mid=l+((r-l)>>1);
    s[0]=0;
    id[1]=0;
    for(int i=1;i<=n;i++){
      s[i]=s[i-1]+a[i]-mid;
      id[i+1]=s[i];
    }
    sort(id+1,id+n+2);
    int m=unique(id+1,id+n+2)-id-1;
    int cnt=0;
    memset(sum,0,sizeof(int)*(m+2));
    int idxx=lower_bound(id+1,id+m+1,0)-id;
    upd(idxx,1,m);
    for(int i=1;i<=n;i++){
      int idx=lower_bound(id+1,id+m+1,s[i])-id;
      cnt+=qry(idx);
      upd(idx,1,m);
      if(cnt>=tot-k+1)break;
    }
    if(cnt>=tot-k+1)l=mid;
    else r=mid;
  }
  cout<<l;
  return 0;
}
```
::::

注：本文使用了 AI 优化表述，但大体内容为本人所写。

---

### 题解 11：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：lcliruiyan（UID 1337506）
- 发布时间：2026-12-12 21:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dby0j93p

[题目传送门](https://www.luogu.com.cn/problem/AT_abc488_e)

## 题目思路

看到十分具有标志性的“算术平均值”，容易想到应该与分数规划有些联系。由于分数规划的精髓是将分式转化为和式，所以我们先来推个式子。

假设一个子数组的平均值小于一个数 $x$，即 $\dfrac{a_l+\cdots+a_r}{r-l+1}<x$。去除分母之后，这个式子等价于 $a_l+\cdots+a_r<x \times (r-l+1)$。我们发现，右边等价于 $r-l+1$ 个 $x$ 相加。让不等号两边同时减去 $x \times (r-l+1)$，得到 $(a_l-x)+(a_{l+1}-x)+\cdots+(a_n-x)<0$。令 $pre_i=pre_{i-1}+a_i-x$，那么有 $pre_r-pre_{l-1}<0$，即 $pre_{l-1}>pre_r$。

由于 $l-1<r$，所以子数组平均值小于 $x$，就相当于 $pre$ 数组出现了一个逆序对。因此，平均值小于 $x$ 的子数组个数就是 $pre$ 数组的逆序对个数。根据 $pre$ 数组的定义，我们可以得到 $pre_i=a_1+a_2+\cdots+a_i-i \times x$，所以当 $x$ 增大时，逆序对个数也是单调递增的，具有单调性，因此可以对 $x$ 进行二分找到满足逆序对个数小于 $k$ 的最大的 $x$。

二分时间复杂度 $O(\log a_i)$，求逆序对时间复杂度 $O(n \log n)$，总时间复杂度 $O(n \log n \log a_i)$。

## code

逆序对计数使用归并排序和树状数组都可以，但是归并排序常数更小。注意逆序对找的是 $pre$ 数组的逆序对，而不是原来 $a$ 数组的逆序对。

::::success[正确代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int n,m,k,a[100005],s[100005],tmp[100005],cnt;
void mergesort(int l,int r){
    if(l>=r)return;
    int mid=(l+r)/2;
    mergesort(l,mid);
	mergesort(mid+1,r);
    int i=l,j=mid+1,p=l;
    while(i<=mid&&j<=r){
        if(s[i]<=s[j])tmp[p++]=s[i++];
        else{
			cnt+=(mid-i+1);
			tmp[p++]=s[j++];
		}
    }
    while(i<=mid)tmp[p++]=s[i++];
    while(j<=r)tmp[p++]=s[j++];
    for(int q=l;q<=r;q++)
		s[q]=tmp[q];
}
bool check(int x){
    s[0]=0;
    for(int i=1;i<=n;i++)
		s[i]=s[i-1]+a[i]-x;
    cnt=0;
    mergesort(0,n);
    return cnt<k;
}
signed main(){
    cin>>n>>k;
    int maxa=0;
    for(int i=1;i<=n;i++){
        cin>>a[i];
        maxa=max(maxa,a[i]);
    }
    int l=0,r=maxa+1,ans=0;
    while(l+1<r){
        int mid=(l+r)/2;
        if(check(mid))l=mid;
        else r=mid;
    }
    cout<<l;
    return 0;
}
```
::::

---

### 题解 12：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：pressure（UID 753944）
- 发布时间：2026-12-13 08:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xkhs2ixo

### 题目大意

给定一个长度为 $n$ 的数组，要求找到区间平均值第 $k$ 大的那个平均值，输出整数部分。

### 思路推导

这题很容易发现我们只需要输出整数部分，而数据范围是 $1\le n \le10^5$，那这不就是为二分量身定做的吗？

那接下来的问题就是判断某一个平均值的排名，也就是找到比它小的平均值有几个，根据平均值定义：

$$\frac{1}{M}\sum_{i=1}^{M}{B_i} \le X$$
$$\frac{1}{M}\sum_{i=1}^{M}{B_i}-X \le 0$$
$$\frac{\sum_{i=1}^{M}{B_i}-MX}{M} \le 0$$
$$\frac{\sum_{i=1}^{M}{(B_i-X)}}{M} \le 0$$
$$\sum_{i=1}^{M}{(B_i-X)} \le 0$$
也就是找到一个区间使得
$$\sum_{i=l}^{r}{(a_i-X)} \le 0$$

看到这个我们会想到什么？前缀和！对，前缀和，那我们加上前缀和，令 $pre_i=\sum_{j=1}^{i}{(a_i-X)}=pre_{i-1}+(a_i-X)$，那么这个式子就成了

$$pre_r-pre_{l-1} \le 0$$
$$pre_r \le pre_{l-1}$$

其中 $r \ge l$，那我们又发现什么？这是逆序对！我们可以直接归并或者离散化加树状数组求逆序对，这里我用的是离散化加树状数组。我们可以计算一下时间复杂度复杂度：二分次数 $O(\log V)$，每次检查需排序和树状数组操作 $O(n \log n)$，总时间复杂度 $O(n \log n \log V)$。

### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,k,a[100010],b[100010],c[100010],tr[100010],idx,l,r,m;
void add(int y)
{
    for(int i=y;i<=idx;i+=i&(-i)) tr[i]++;
}
int qry(int y)
{
    int res=0;
    for(int i=y;i>=1;i-=i&(-i)) res+=tr[i];
    return res;
}
int ck(int y)
{
    c[0]=0;
    b[0]=0;
    for(int i=1;i<=n;i++)
    {
        c[i]=c[i-1]+a[i]-y;
        b[i]=c[i];
    }
    sort(b,b+n+1);
    idx=unique(b,b+n+1)-b;
    for(int i=1;i<=idx;i++) tr[i]=0;
    int res=0;
    for(int i=0;i<=n;i++)
    {
        int s=lower_bound(b,b+idx,c[i])-b+1;
        res+=qry(idx)-qry(s);
        add(s);
    }
    return res;
}
signed main()
{
    ios::sync_with_stdio(0);cin.tie(0);
    cin>>n>>k;
    for(int i=1;i<=n;i++) cin>>a[i];
    l=0;r=1000000001;
    while(l+1!=r)
    {
        m=(l+r)/2;
        if(ck(m)<k) l=m;
        else r=m;
    }
    cout<<l;
    return 0;
}
```

---

### 题解 13：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：limaotong（UID 1417265）
- 发布时间：2026-12-13 10:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/acfr0k43

差点场绿。

考虑二分 $x$，计算有多少个区间平均值严格小于 $x$，那么这个数应该严格小于 $K$，如果等于 $K$ 那么应该输出 $x-1$ 但这样会输出 $x$。

然后考虑如何计算平均值。设 $s_i$ 为 $A_1+A_2+\dots+A_i$，计算的区间为 $[l,r]$，那么平均值可以表示为 $\frac{s_r-s_{l-1}}{r-l+1}$，判断条件为
$$\frac{s_r-s_{l-1}}{r-l+1}<x$$
$$s_r-s_{l-1}<x(r-l+1)$$
$$s_r-s_{l-1}<xr-x(l-1)$$
$$s_r-xr<s_{l-1}-x(l-1)$$
$$A_1+A_2+\dots+A_r-xr<A_1+A_2+\dots+A_{l-1}-x(l-1)$$
$$(A_1-x)+(A_2-x)+\dots+(A_r-x)<(A_1-x)+(A_2-x)+\dots+(A_{l-1}-x)-x(l-1)$$
设 $B_i$ 为 $A_i-x$，$p_i$ 为 $B_1+B_2+\dots+B_i$，那一坨可以表示为 $p_r<p_{l-1}$，那就等价于求 $p$ 中的逆序对个数，算出来求就行了。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ft first
#define sd second
#define fs(i,x,y) for(int i=(x);i<=(y);i++)
#define fj(i,x,y) for(int i=(x);i>=(y);i--)
#define len(s) s.length()
#define mht(a,b,x,y) (fabs(x-a)+fabs(y-b))
#define juli(a,b,x,y) (sqrt((x-a)*(x-a)+(y-b)*(y-b)))
#define numb(c) (c-'0')
#define pii pair<int,int>
int n,k,a[100005],b[100005],c[100005],ma=0,sum;
void solve(int l,int r){
    if(l>=r)return;
    int mid=(l+r)/2;
    solve(l,mid);solve(mid+1,r);
    int i=l,j=mid+1,k=l-1;
    while(i<=mid&&j<=r){
        if(b[i]<=b[j])c[++k]=b[i++];
        else c[++k]=b[j++],sum+=mid-i+1;
    }
    while(i<=mid)c[++k]=b[i++];
    while(j<=r)c[++k]=b[j++];
    fs(i,l,r)b[i]=c[i];
}
bool check(int x){
	sum=0;b[0]=0;
	fs(i,1,n)b[i]=a[i]-x,b[i]+=b[i-1];
	solve(0,n);
	return sum<k;
}
signed main(){
	std::ios::sync_with_stdio(false);
	cin.tie(0); 
	cout.tie(0);
	cin>>n>>k;
	fs(i,1,n)cin>>a[i],ma=max(ma,a[i]);
	int l=0,r=ma,ans=0;
	while(l<=r){
		int mid=l+(r-l)/2;
		if(check(mid))l=mid+1,ans=mid;
		else r=mid-1;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 14：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：Jian_ak5ac_simple（UID 1343796）
- 发布时间：2026-12-13 22:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y6l1ikgy

赛时交的第六题，调了半天，神秘二分题。

可以二分最终的答案是什么，检查的话就是看平均数小于检查值的区间数是否不小于 $k$。

设 $x$ 为需检查的值，设 $len$ 为区间长度。

想想检查如何优化成线性，可以推个式子：

$$
\frac{1}{len}\sum_{i=l}^{r} a_i < x
$$

$$
\sum_{i=l}^{r} a_i < x \cdot len
$$

$$
\sum_{i=l}^{r} (a_i-x) < 0
$$

令 $p_i = \sum_{j=1}^i (a_j-x)$。

可以得出以下式子：

$$
p_{r} - p_{l-1} < 0
$$

$$
p_{r} < p_{l-1}
$$

因此就是求 $p$ 数组的逆序对个数，注意 $p$ 数组下标从 $0$ 开始，并且二分出来的结果还有减一。

代码如下：

```cpp
#include<bits/stdc++.h>
#include<cmath>
#define fr(i,a,b) for(int i=(a);i<=(b);i++)
#define rf(i,a,b) for(int i=(a);i>=(b);i--)
#define ll long long
#define pb push_back
#define mk make_pair
#define se second
using namespace std;
const int N = 1e5+2;
int n;
ll res,k,a[N],p[N],q[N];
void f(int l,int r){
	if(l==r)return ; 
	int m = (l+r)>>1;
	f(l,m);f(m+1,r);
	int i = l,j = m+1,c = 1;
	while(i<=m&&j<=r){
		if(p[i]<=p[j])q[c++] = p[i++];
		else q[c++] = p[j++],res+=m-i+1;
	}
	while(i<=m)q[c++] = p[i++];
	while(j<=r)q[c++] = p[j++];
	fr(ii,l,r)p[ii] = q[ii-l+1];
}
bool check(int x){
	res = p[0] = 0;
	fr(i,1,n)p[i] = p[i-1]+a[i]-x;
	f(0,n);
	return res>=k;
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>k;
	fr(i,1,n)cin>>a[i];
	ll l = 0,r = 1e9+1,mid,ans = 1e9+1;
	while(l<=r){
		mid = (l+r)/2;
		if(check(mid))r = mid-1,ans = min(ans,mid);
		else l = mid+1;
	}
	cout<<ans-1;
	return 0;
}



```

---

### 题解 15：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：Gavinzhou（UID 1320771）
- 发布时间：2026-12-13 18:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cur4t16w

这个屑花了 $40$ 分钟才做出一道绿题。

因为题目只说求整数部分，不要求具体是哪一个区间。因为随着整数部分的增大，平均数小于这个整数的区间个数是不减的，所以考虑二分。

::::info[代码片段]

```cpp
int l=0,r=1e9;
int ans=-1;
while(l<=r){
    int mid=(l+r)/2;
    if(calc(mid)<k){//平均数严格比 mid 小的区间个数如果比 k 小。
        ans=mid;
        l=mid+1;
    }else{
        r=mid-1;
    }
}
```

::::

其中的计数函数就是求平均数小于某个数的区间的个数。

如何求平均数小于某个数的区间的个数呢？

先把式子列出来，如果一个区间平均数小于某个数，不妨设为 $x$。则需要满足

$$ \frac{1}{r-l+1}\sum_{i=l}^{r} a_i < x $$

等价于

$$\frac{1}{r-l+1}\sum_{i=l}^{r} {a_i-x} < 0 $$

等价于

$$\sum_{i=l}^{r} {a_i-x} < 0 $$

也就是说，求平均数小于 $x$ 的区间的个数，只需要把每个数减去 $x$，然后看有多少个区间和小于 $0$。

先把改完后的数组前缀和，设前缀和数组为 $S$。则又转换为有多少对 $(i,j)$ 满足 $i < j $ 且 $S_i > S_j$。就相当于求逆序对，使用树状数组或者归并排序都可以，由于用树状数组需要离散化，这里选用归并排序。

::::info[代码片段]

```cpp
int t[100005];
int tt[100005];
int cnt=0;//逆序对个数
void merge(int l,int r){
    int mid=(l+r)/2;
    int i=l,j=mid+1,cur=l;
    while(i<=mid&&j<=r){
        if(t[i]<=t[j]){
            tt[cur++]=t[i++];
        }else{
            cnt+=mid-i+1;
            tt[cur++]=t[j++];
        }
    }
    while(i<=mid) tt[cur++]=t[i++];
    while(j<=r) tt[cur++]=t[j++];
    for(int p=l;p<=r;p++){
        t[p]=tt[p];
    }
}
void merge_sort(int l,int r){
    if(l==r) return ;
    int mid=(l+r)/2;
    merge_sort(l,mid);
    merge_sort(mid+1,r);
    merge(l,r);
}
int calc(int lim){
    t[0]=0;
    for(int i=1;i<=n;i++){
        t[i]=t[i-1]+a[i]-lim;//这里可以直接求前缀和
    }
    cnt=0;
    merge_sort(0,n);
    return cnt;
}
```
::::

::::success[完整代码]

```cpp
//Write by Luogu_Gavinzhou AT_Gavin_Guo
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
int n,k;
int a[100005];
int t[100005];
int tt[100005];
int cnt=0;
void merge(int l,int r){
    int mid=(l+r)/2;
    int i=l,j=mid+1,cur=l;
    while(i<=mid&&j<=r){
        if(t[i]<=t[j]){
            tt[cur++]=t[i++];
        }else{
            cnt+=mid-i+1;
            tt[cur++]=t[j++];
        }
    }
    while(i<=mid) tt[cur++]=t[i++];
    while(j<=r) tt[cur++]=t[j++];
    for(int p=l;p<=r;p++){
        t[p]=tt[p];
    }
}
void merge_sort(int l,int r){
    if(l==r) return ;
    int mid=(l+r)/2;
    merge_sort(l,mid);
    merge_sort(mid+1,r);
    merge(l,r);
}
int calc(int lim){
    t[0]=0;
    for(int i=1;i<=n;i++){
        t[i]=t[i-1]+a[i]-lim;
    }
    //统计逆序对，考虑归并
    cnt=0;
    merge_sort(0,n);
    return cnt;
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n>>k;
    for(int i=1;i<=n;i++){
        cin>>a[i];
    }
    int l=0,r=1e9;
    int ans=-1;
    while(l<=r){
        int mid=(l+r)/2;
        if(calc(mid)<k){//严格比mid小的平均数个数小于k
            ans=mid;
            l=mid+1;
        }else{
            r=mid-1;
        }
    }
    cout<<ans;
    return 0;
}
```

::::

---

### 题解 16：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：TobeeckW（UID 1823615）
- 发布时间：2026-12-13 15:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i6o32qax

### 思路：二分答案

题目要求求解所有子区间平均值中第 $K$ 小的值 $X$ 的整数部分 $\lfloor X \rfloor$。答案显然具有单调性，因此考虑二分这个整数部分，设为 $\text{mid}$。

接下来考虑如何写 `check(mid)`：我们只需要统计有多少个区间的平均值**严格小于** $\text{mid}$，再与 $K$ 比较即可。

这里需要注意，因为我们枚举的是**整数部分** $\lfloor X \rfloor$（即满足 $\text{mid} \le X$ 的**最大整数**），所以判断条件是“严格小于 $\text{mid}$ 的区间个数小于 $K$”：

- 如果 $\text{mid} \le X$，那么所有平均值严格小于 $\text{mid}$ 的区间，也必然严格小于 $X$。由于 $X$ 是第 $K$ 小的平均值，严格小于 $X$ 的区间最多只有 $K - 1$ 个，因此此时计数结果一定小于 $K$；
- 反之，如果 $\text{mid} > X$，那么排在前 $K$ 小的区间（它们的平均值均小于等于 $X$，从而也严格小于 $\text{mid}$）都会被统计进去，此时计数结果一定大于等于 $K$。

接下来考虑如何快速统计平均值严格小于 $\text{mid}$ 的区间个数。

记前缀和数组 $pre_i = \sum_{j=1}^i A_j$（其中 $pre_0 = 0$）。对于任意区间 $[l, r]$（$1 \le l \le r \le N$），其平均值严格小于 $\text{mid}$ 的条件为：

$$\frac{pre_r - pre_{l-1}}{r - (l - 1)} < \text{mid}$$

将分母乘到右侧并移项整理：

$$pre_r - \text{mid} \cdot r < pre_{l-1} - \text{mid} \cdot (l - 1)$$

令辅助数组 $b_i = pre_i - \text{mid} \cdot i$（$0 \le i \le N$，特别地 $b_0 = 0$），上述不等式转化为：

$$b_{l-1} > b_r \quad (0 \le l - 1 < r \le N)$$

因此，统计平均值严格小于 $\text{mid}$ 的区间个数，等价于求序列 $b_0, b_1, \ldots, b_N$ 中的**逆序对总数**。

接下来就是一个经典的求逆序对过程，离散化后用树状数组套板子即可。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long

constexpr int MAXN = 100005;
int pre[MAXN], arr[MAXN], n, k;
int b[MAXN];
int tree[MAXN];
vector<int> all_x;
int limit;

int get_idx(int x) {
    return lower_bound(all_x.begin(), all_x.end(), x) - all_x.begin() + 1;
}

int lowbit(int x) {
    return x & -x;
}

void add(int x, int val) {
    for (; x <= limit; x += lowbit(x)) tree[x] += val;
    return;
}

int query(int x) {
    int res = 0;
    for (; x > 0; x -= lowbit(x)) res += tree[x];
    return res;
}

bool check(int mid) {
    all_x.clear();
    for (int i = 1; i <= n; i++) {
        b[i] = pre[i] - mid * i;
        all_x.push_back(b[i]);
    }
    all_x.push_back(0);
    sort(all_x.begin(), all_x.end());
    all_x.erase(unique(all_x.begin(), all_x.end()), all_x.end());
    limit = all_x.size();

    add(get_idx(0), 1);
    int ans = 0;
    int curr = 1;
    for (int i = 1; i <= n; i++) {
        int u = curr - query(get_idx(b[i]));
        ans += u;
        curr++;
        add(get_idx(b[i]), 1);
    }

    for (int i = 1; i <= limit; i++) {
        tree[i] = 0;
    }
    return ans < k;
}

void solve() {
    cin >> n >> k;
    for (int i = 1; i <= n; i++) {
        cin >> arr[i];
        pre[i] = pre[i - 1] + arr[i];
    }
    int l = 1, r = pre[n], ans = 0;
    while (l <= r) {
        int mid = (l + r) >> 1;
        if (check(mid)) {
            ans = mid;
            l = mid + 1;
        } else {
            r = mid - 1;
        }
    }
    cout << ans << '\n';
    return;
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    solve();
    return 0;
}
```

---

### 题解 17：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：gukecheng（UID 1352198）
- 发布时间：2026-12-13 12:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2lq8hsa5

考虑二分答案，问题转化为求一共有多少段区间满足平均值小于 $mid$。

考虑将 $N$ 个数全都减去 $mid$，平均值小于 $mid$ 就变成了小于 $0$。

设前 $i$ 个数的和为 $S_i$，对于区间 $[l,r]$，平均值就为 $\dfrac{1}{r-l+1}(S_r-S_{l-1})$，由于 $\dfrac{1}{r-l+1}$ 一定为正数，所以正负只和 $S_r-S_{l-1}$ 有关，所以求多少段区间满足平均值小于 $0$，就变成了求有多少对 $(l,r)$ 满足 $S_r\lt S_{l-1}$，$1 \leq l \leq r \leq N$ 这个问题可以离散化加树状数组解决，并且 $S_0$ 也要考虑，具体看代码。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n;long long k;
int a[100010];long long b[100010];
long long sum[100010],sum1[100010];
long long tr[100010];
void add(int x)
{
	while(x<=n+1)
	{
		tr[x]++;
		x+=x&-x;
	}
}
int qian(int x)
{
	int ret=0;
	while(x)
	{
		ret+=tr[x];
		x-=x&-x;
	}
	return ret;
}
bool check(int mid)
{
	memset(tr,0,sizeof(tr));
	long long ret=0;
	for(int i=1;i<=n;i++)
	{
		b[i]=a[i]-mid;
		sum[i]=sum[i-1]+b[i];
		sum1[i]=sum[i-1]+b[i];
	}
	sum[n+1]=0;
	sum1[n+1]=0;
	sort(sum1+1,sum1+2+n);
	int len=unique(sum1+1,sum1+2+n)-sum1-1;
	sum[n+1]=lower_bound(sum1+1,sum1+2+n,sum[n+1])-sum1;
	add(sum[n+1]);
	for(int i=1;i<=n;i++)
	{
		sum[i]=lower_bound(sum1+1,sum1+2+n,sum[i])-sum1;
		int t=qian(sum[i]);
//		if(mid==2)
//		{
//			printf("%d %d\n",sum[i],t);
//		}
		ret+=i-t;
		add(sum[i]);
	//	if(mid==2)
	//	{
	//		printf("%lld %lld\n",ret,sum[i]);
	//	}
	}
	return ret>=k;
}
int main()
{
	
	scanf("%d%lld",&n,&k);
	for(int i=1;i<=n;i++) scanf("%d",&a[i]);
	int l=1,r=1000000001,best=r;
	while(l<=r)
	{
		int mid=(l+r)/2;
		if(check(mid))
		{
			r=mid-1;
			best=mid;
		}
		else l=mid+1;
		
	}
	printf("%d\n",best-1);
	return 0;
}


```

---

### 题解 18：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：good163（UID 1236589）
- 发布时间：2026-12-13 11:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ykehjli1

::::info[前言]

哦不我又又又因为去玩实况忘记打 abc 了。实况好玩&#x1F603;

好吧我们来品鉴下这道 abc 的 E 题吧。

等等，这不是个二分的事吗。让我们推一下计数条件。

10min...

A 了。感觉像道黄。这么水的 E 一定会有很多人过吧。

看榜，赛时只过了 1500 个？等等，怎么是绿题&#x1F914;

糖糖发言勿喷谢谢。&#x1F97A;
::::

注意到题目只要求我们求出第 $k$ 小值的整数部分，那我们可以进行转化：若平均数 $<x$ 的数量 $<k$ 且平均数 $<x+1$ 的数量 $\ge k$，那我们就可以确定 $x$ 就是答案。这个找 $x$ 的过程可以二分优化。

接下来考虑如何求平均数 $<x+1$ 的数量，即求满足以下式子的区间 $[l+1,r](0 \le l < r \le n)$ 个数：

$$$
\frac{q_r-q_l}{r-l}<x+1
$$$

其中 $q$ 为前缀和数组，即 $q_n=\sum\limits_{i=1}^n a_i$。

然后推一下式子很容易可以得到：

$$$
q_r-r(x+1)<q_l-l(x+1)
$$$

然后发现是一个逆序对问题，用扫描线扫一遍就可以了。

时间复杂度为 $O(n\log n\log V)$。

[Submission](https://atcoder.jp/contests/abc488/submissions/81469333)

---

### 题解 19：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：Fail_Void_Vanish（UID 1296826）
- 发布时间：2026-12-13 10:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/amyvzqad

板板题，对于这种做法来说。

---

题目需要求第 $k$ 小平均数的整数部分。

显然可以二分，并且只用二分整数。

记当前判定为 $\lfloor \frac{l + r}{2} \rfloor = mid$，可得整数部分**小于** $mid$ 的平均数数量，记作 $r$，若 $r < k$ 则答案在 $[mid ,r]$，否则在 $[l ,mid - 1]$。

若改成小于等于还要算平均数为 $(mid ,mid + 1)$ 的数量，因为这些整数部分也是 $mid$，不然会误判 WA，两者本质相同。

下面是经典分数规划。

$$\begin{aligned}
\frac{\sum_{i = 1}^m a_i }{m} & < mid \\
\sum_{i = 1}^m a_i  & < mid \times m \\

\sum_{i = 1}^m (a_i - m)  & < 0
\end{aligned}

$$

记 $\{b_i\} = \{a_i - mid\}$，本质求 $\{b_i\}$ 有多少个连续子数组，使得和小于 $0$。

也就是[这题](https://www.luogu.com.cn/problem/AT_abc484_e)，链接里的需要个小容斥。

显然要前缀和，记 $p_i = \sum_{j = 1}^i b_i$，合法的区间 $[i ,j]$ 当且仅当 $p_j - p_{i - 1} < 0$，枚举 $i$，移项得到 $p_j < p_{i - 1}$，$i - 1 \in [0 ,j - 1]$。

如果 $p$ 很小，直接用 BIT（树状数组）维护即可。

考虑到 $p$ 可能很大，直接离散化，注意加上 $p_0 = 0$。


:::info[]

```cpp
inline void add(int x ,int v) {
    // BIT 基本操作。
} inline int query(int x) { 
  // BIT 基本操作。
}

inline bool check(int mid){
    /* 记录 b[i] = a[i] - mid，pre[i] 为 b[i] 的前缀和，并离散化，tot 为不同数数量。 */
    int bit = get(0) ; // get(x) 为离散化后 x 的值，我代码没这个函数，这里只是简化 lower_bound。
    add(bit ,1) ;
    up(i ,1 ,n) {
        pre[i] = get(pre[i]);
        
        ans += i - query(pre[i]); 
        add(pre[i] ,1);
    }
    up(i ,1 ,n) add(pre[i] ,-1); // 清空。
    add(bit ,-1);
    
    return ans < k ;
}
namespace lolcrying {

    signed main() {
    		/* 读入。 */
        
        int l = 0 ,r = 1e9 ,res = 0 ;
        while(l <= r) {
            int mid = ((l + r) >> 1);
            if(check(mid)) l = mid + 1 ,res = mid ;
            else r = mid - 1;
        } writeln(res);
        
		return 0;
	}
}

```

:::

---

### 题解 20：AT_abc488_e

- 作者：Big_Cake_awa（UID 1529225）
- 发布时间：2026-12-13 10:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8v9ivlh1

简单题。整数部分是唬人的，实际上就是向下取整。

对于平均数，想到二分。对于 $mid$，把每个 $a_i$ 减去 $mid$，最后看能不能选出 $k$ 个和 $<0$ 的区间。

那么现在就是求有多少个区间和 $<0$ 了。把这个东西转化到前缀和上，就是求逆序对的个数，离散化一下树状数组扫一遍就可以了。

:::success[AC code]
```cpp
const int N = 1e5 + 8;
int n;
ll k;
ll a[N], b[N];
ll len, u[N];
struct BIT {
#define lowbit(x) x & -x
	int l;
	int c[N];
	void init(int le) {
		l = le;
		rep(i, 1, l) c[i] = 0;
	}
	void upd(int pos, int v) {
		while(pos <= l) {
			c[pos] += v;
			pos += lowbit(pos);
		}
	}
	int qry(int pos) {
		int res = 0;
		while(pos) {
			res += c[pos];
			pos -= lowbit(pos);
		}
		return res;
	}
}fenwick;
bool chk(int mid) {
	len = 0;
	u[++len] = 0;
	rep(i, 1, n) u[++len] = b[i] = b[i - 1] + a[i] - mid;
	sort(u + 1, u + len + 1);
	len = unique(u + 1, u + len + 1) - u - 1;
	fenwick.init(len);
	ll cnt = 0;
	rep(i, 0, n) {
		int it = lower_bound(u + 1, u + len + 1, b[i]) - u;
		cnt += fenwick.qry(len) - fenwick.qry(it);
		fenwick.upd(it, 1);
	}
	return cnt >= k;
}
int main()
{
	read(n); read(k);
	rep(i, 1, n) read(a[i]);
	int l = 1, r = 1e9, ans = 1e9;
	while(l <= r) {
		int mid = (l + r) >> 1;
		if(chk(mid)) r = mid - 1;
		else l = mid + 1, ans = mid;
	}
	print(ans);
	return 0;
}
```
:::

---

### 题解 21：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：zhangruotian（UID 1683313）
- 发布时间：2026-12-13 09:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s9f47k0m

~~？！典典！？~~

# 思路

可以二分一个 $x$。去判断有多少个子数组的平均值严格小于 $x+1$。这里用严格小于 $x+1$ 而不是小于等于 $x$ 的原因是~~我 $x$ 没过~~会有边界问题。

那么如果有大于等于 $k$ 个子数组不满足，那么说明这个答案是符合条件的，只不过不是最小的，答案会在 $x$ 的左边，那么 $r=mid$。

否则 $l=mid$。

接下来考虑 check 怎么写。

观察下面这个不等式：

$$
\frac{a_l+a_{l+1}+...+a_r}{r-l+1}<x+1
$$

它的意义是区间 $[l,r]$ 的平均数严格小于 $x+1$。

去分母，得：

$$
a_l+a_{l+1}+...+a_r<(x+1)(r-l+1)
$$

移项，得：

$$
a_l-(x+1)+a_{l+1}-(x+1)+...+a_r-(x+1)<0
$$

这个时候就很显然了。令 $b_i=a_i-(x+1)$。再在 $b$ 上做前缀和，令 $s_i=\sum^i_{j=1} b_j$。

则区间 $[l,r]$ 的平均值严格小于 $x+1$ 可以写成这样：

$$
b_l+b_{l+1}+...+b_r<0
$$

即：

$$
s_r-s_{l-1}<0
$$

即：

$$
s_r<s_{l-1}
$$

所以这个是时候就是求逆序对了，离散化一下前缀和然后树状数组维护就做完了。

最终的答案是 $r$。

::::success[[AC code](https://atcoder.jp/contests/abc488/submissions/81454497)]
```cpp
// Copyright 2026 (C) FFT_lg2
//All rights reserved
#include<bits/stdc++.h>
using namespace std;

#define int long long
template<class T>
void gmax(T &x,T y){x=max(x,y);}
template<class T>
void gmin(T &x,T y){x=min(x,y);}

struct fw{
    vector<int> a;int n;
    void sz(int x){a.resize(x+1),n=x;}
    void upd(int x,int y){for(;x<=n;x+=x&-x) a[x]+=y;}
    int query(int x){
        int res=0;
        for(;x;x-=x&-x) res+=a[x];
        return res;
    }
};

    
void solve(){
    int n,k;cin>>n>>k;
    vector<int> a(n+1);
    for(int i=1;i<=n;i++) cin>>a[i];
    int r=*max_element(a.begin()+1,a.end()),l=*min_element(a.begin()+1,a.end())-1;
    auto check=[&](int x){
        vector<int> b(n+1);
        for(int i=1;i<=n;i++) b[i]=a[i]-(x+1);
        vector<int> s(n+1);
        for(int i=1;i<=n;i++) s[i]=s[i-1]+b[i];
        vector<int> v={0};
        for(int i=1;i<=n;i++) v.push_back(s[i]);
        sort(v.begin(),v.end());
        v.erase(unique(v.begin(),v.end()),v.end());
        fw t;t.sz(v.size());
        t.upd(lower_bound(v.begin(),v.end(),s[0])-v.begin()+1,1);
        int sum=0;
        for(int i=1;i<=n;i++){
            int id=lower_bound(v.begin(),v.end(),s[i])-v.begin()+1;
            sum+=t.query(v.size())-t.query(id);
            t.upd(id,1);
        }
        return sum>=k;
    };
    while(l+1<r){
        int mid=l+r>>1;
        if(check(mid)) r=mid;
        else l=mid;
    }
    cout<<r<<endl;
}

signed main(){
    cin.tie(0)->sync_with_stdio(0);
    solve();
}
```
::::

---

### 题解 22：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-12-13 09:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tbsjo6nz

以下内容为赛时记录。

假设二分答案为 $m id$ 呢？

考虑多少个更小：

$$
\dfrac{\sum_{i= l } ^ r a_ i}{r - l + 1}<mid\Longleftrightarrow \sum_{i=l}^ra_i<\sum_{i=l}^r mid\Longleftrightarrow\sum_{i=l}^ra_i-mid<0
$$

然后 $b_i=a_i-mid$。就是枚举左端点，然后右端点就是：

$$
pre_r-pre_{l-1}<0\Longleftrightarrow pre_r<pre_{l-1}
$$

查询有多少个更小的。这个可以倒序然后离散化，树状数组。

二分时有些细节，如果 $mid \le A$，那么此时 $<mid$ 的个数满足 $\le k-1$。

如果 $mid \ge A + 1$，那么此时 $<mid $ 的个数满足 $\ge k$。

我偷懒使用了 spn_multiset。

:::info[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define fir(i, l, r) for(int i = l; i <= r; i++)
#define fpr(i, r, l) for(int i = r; i >= l; i--)
#define full(v) v.begin(), v.end()
#define endl '\n'
const int maxn = 1e5 + 10;
#define int long long
int a[maxn], pre[maxn], b[maxn];
#ifndef SPN_SET_H
#define SPN_SET_H
template <class T, class Cmp, const bool Diff>
class _spn_set_base {
private:
    static constexpr size_t     _load = 150;
    Cmp                         cmp;            
    size_t                      _size;
    std::vector<std::vector<T>> lists;
    std::vector<T>              maxes;
    size_t*                     index;
    
    void build                      ()               noexcept;
    std::pair<size_t, size_t> pos   (size_t)         noexcept;
    size_t                    loc   (size_t, size_t) noexcept;
    void                      split (size_t)         noexcept;
    void                      merge (size_t)         noexcept;
public:
    _spn_set_base() : cmp(), _size(0), index(nullptr) {}
    template <class It> _spn_set_base(const It& _begin, const It& _end) 
    : cmp(), _size(0), index(nullptr) {extend(_begin, _end);}
    template <class It> 
    void build_from_sorted(const It& _begin, const It& _end) noexcept;
    
    size_t size          ()                     const noexcept;
    bool   empty         ()                     const noexcept;
    void   clear         ()                     noexcept;
    void   shrink_to_fit ()                     noexcept;
    template <class It> 
    void   extend        (const It&, const It&)         ;
    bool   insert        (const T&)                     ;
    bool   erase         (const T&)                     ;
    T      kth           (size_t)                       ;
    T      operator[]    (size_t)                       ;
    T      front         ()                     const noexcept; 
    T      back          ()                     const noexcept; 
    size_t lower_bound   (const T&)             noexcept;
    size_t upper_bound   (const T&)             noexcept;
    size_t count         (const T&)             noexcept;
    bool   contains      (const T&)             noexcept;
    T      precursor     (const T&)                     ;
    T      successor     (const T&)                     ;
	T      precursor_le  (const T&)                     ;  //民间
	T      successor_ge  (const T&)                     ;  //民间
    void   swap          (_spn_set_base&)       noexcept;

    struct iterator;
    iterator begin       ()                     const noexcept; 
    iterator end         ()                     const noexcept; 
    iterator find        (size_t)                       ;
};
#define SET_TEMP template <class T, class Cmp, const bool Diff>
#define SET_BASE _spn_set_base<T, Cmp, Diff>

SET_TEMP template <class It>
void SET_BASE::build_from_sorted(const It& _begin, const It& _end) noexcept {
    clear(), _size = std::distance(_begin, _end);
    for (size_t i = 0; i < _size; i += _load) {
        lists.emplace_back(_begin + i, _begin + std::min(_size, i + _load));
        maxes.emplace_back(lists.back().back());
    }
};

SET_TEMP void SET_BASE::build() noexcept {
    size_t n = lists.size();
    index = new size_t[n];
    std::fill(index, index + n, 0);
    for (size_t i = 1; i < n; i++) {
        index[i] += lists[i - 1].size();
        if (i + (i & -i) < n) index[i + (i & -i)] += index[i];
    }
}
SET_TEMP std::pair<size_t, size_t> SET_BASE::pos(size_t idx) noexcept {
    if (idx < lists[0].size()) return {0, idx};
    if (!index) build();
    size_t n = lists.size(), p = 0;
    for (size_t i = std::__lg(n); i != (size_t) -1; i--) {
        size_t x = p + (1 << i);
        if (x < n && idx >= index[x]) idx -= index[x], p = x;
    }
    return {p, idx};
}
SET_TEMP size_t SET_BASE::loc(size_t pos, size_t idx) noexcept {
    if (pos == 0) return idx;
    if (!index) build();
    while (pos > 0) idx += index[pos], pos &= pos - 1;
    return idx;
}

SET_TEMP size_t SET_BASE::size() const noexcept {return _size;}
SET_TEMP bool SET_BASE::empty() const noexcept {return maxes.empty();}
SET_TEMP void SET_BASE::clear() noexcept
{_size = 0, lists.clear(), maxes.clear(), index = nullptr;}
SET_TEMP void SET_BASE::shrink_to_fit() noexcept
{lists.shrink_to_fit(), maxes.shrink_to_fit();}

SET_TEMP bool SET_BASE::insert(const T& val) {
    if (maxes.empty()) {
        lists.emplace_back(1, val), maxes.emplace_back(val), _size++;
        return true;
    }
    size_t pos = std::upper_bound(maxes.begin(), maxes.end(), val, cmp) - maxes.begin();
    if (pos == maxes.size()) {
        pos--, lists[pos].emplace_back(val), maxes[pos] = val;
    } else {
        auto it = std::upper_bound(lists[pos].begin(), lists[pos].end(), val, cmp);
        if (Diff && it != lists[pos].begin()) {
            T val0 = *std::prev(it);
            if (!cmp(val, val0) && !cmp(val0, val)) return false;
        }
        lists[pos].insert(it, val);
    }
    _size++, split(pos);
    return true;
}
SET_TEMP void SET_BASE::split(size_t pos) noexcept {
    if (lists[pos].size() > (_load << 1)) {
        std::vector<T> half(lists[pos].begin() + _load, lists[pos].end());
        lists[pos].erase(lists[pos].begin() + _load, lists[pos].end());
        maxes[pos] = lists[pos].back();
        lists.insert(lists.begin() + pos + 1, half);
        maxes.insert(maxes.begin() + pos + 1, half.back());
        index = nullptr;
    } else if (index) {
        size_t n = lists.size();
        for (size_t i = pos + 1; i < n; i += (i & -i)) index[i]++;
    }
}
SET_TEMP template <class It>
void SET_BASE::extend(const It& _begin, const It& _end) {
    ptrdiff_t len = std::distance(_begin, _end);
    if ((len << 2) < (ptrdiff_t) _size) {
        for (It it = _begin; it != _end; it++) insert(*it);
        return;
    }
    std::vector<T> a(_begin, _end);
    for (const std::vector<T>& vec : lists) a.insert(a.end(), vec.begin(), vec.end());    
    std::sort(a.begin(), a.end(), cmp);
    clear(), _size = a.size();
    for (size_t i = 0; i < _size; i += _load) {
        lists.emplace_back(a.begin() + i, a.begin() + std::min(_size, i + _load));
        maxes.emplace_back(lists.back().back());
    }
}

SET_TEMP bool SET_BASE::erase(const T& val) {
    if (maxes.empty()) return false;
    size_t pos = std::lower_bound(maxes.begin(), maxes.end(), val, cmp) - maxes.begin();
    if (pos == maxes.size()) return false;
    size_t idx = std::lower_bound(lists[pos].begin(), lists[pos].end(), val, cmp) - lists[pos].begin();
    if (cmp(lists[pos][idx], val) || cmp(val, lists[pos][idx])) return false;
    
    lists[pos].erase(lists[pos].begin() + idx), _size--;
    size_t n = lists[pos].size();
    if (n > (_load >> 1)) {
        maxes[pos] = lists[pos].back();
        if (index) {
            size_t n = lists.size();
            for (size_t i = pos + 1; i < n; i += (i & -i)) index[i]--;
        }
        return true;
    }
    if (lists.size() > 1) {
        if (pos == 0) pos++;
        merge(pos), split(pos - 1);
        return true;
    }
    if (n > 0) maxes[pos] = lists[pos].back();
    else lists.erase(lists.begin() + pos), maxes.erase(maxes.begin() + pos), index = nullptr;
    return true;
}
SET_TEMP void SET_BASE::merge(size_t pos) noexcept {
    lists[pos - 1].insert(lists[pos - 1].end(), lists[pos].begin(), lists[pos].end());
    maxes[pos - 1] = lists[pos - 1].back();
    lists.erase(lists.begin() + pos), maxes.erase(maxes.begin() + pos), index = nullptr;
}

SET_TEMP T SET_BASE::kth(size_t k) {
    if (k >= _size) throw std::out_of_range("index out of range");
    auto [a, b] = pos(k); return lists[a][b];
}
SET_TEMP T SET_BASE::operator[] (size_t k) {return kth(k);}
SET_TEMP T SET_BASE::front() const noexcept {return lists[0][0];}
SET_TEMP T SET_BASE::back() const noexcept {return maxes.back();}

SET_TEMP size_t SET_BASE::lower_bound(const T& val) noexcept {
    if (maxes.empty()) return 0;
    size_t pos = std::lower_bound(maxes.begin(), maxes.end(), val, cmp) - maxes.begin();
    if (pos == maxes.size()) return _size;
    return loc(pos, std::lower_bound(lists[pos].begin(), lists[pos].end(), val, cmp) - lists[pos].begin());
}
SET_TEMP size_t SET_BASE::upper_bound(const T& val) noexcept {
    if (maxes.empty()) return 0;
    size_t pos = std::upper_bound(maxes.begin(), maxes.end(), val, cmp) - maxes.begin();
    if (pos == maxes.size()) return _size;
    return loc(pos, std::upper_bound(lists[pos].begin(), lists[pos].end(), val, cmp) - lists[pos].begin());
}
SET_TEMP bool SET_BASE::contains(const T& val) noexcept {
    if (maxes.empty()) return false;
    size_t pos = std::lower_bound(maxes.begin(), maxes.end(), val, cmp) - maxes.begin();
    if (pos == maxes.size()) return false;
    size_t idx = std::lower_bound(lists[pos].begin(), lists[pos].end(), val, cmp) - lists[pos].begin();
    return !cmp(val, lists[pos][idx]) && !cmp(lists[pos][idx], val);
}
SET_TEMP size_t SET_BASE::count(const T& val) noexcept {
    if (Diff) return contains(val);
    if (maxes.empty()) return 0;
    size_t l = std::lower_bound(maxes.begin(), maxes.end(), val, cmp) - maxes.begin();
    if (l == maxes.size()) return 0;
    size_t r = std::upper_bound(maxes.begin(), maxes.end(), val, cmp) - maxes.begin();
    size_t x = std::lower_bound(lists[l].begin(), lists[l].end(), val, cmp) - lists[l].begin();
    if (r == maxes.size()) return _size - loc(l, x);
    size_t y = std::upper_bound(lists[r].begin(), lists[r].end(), val, cmp) - lists[r].begin();
    if (l == r) return y - x;
    return loc(r, y) - loc(l, x);
}

SET_TEMP T SET_BASE::precursor(const T& val) {
    if (cmp(maxes.back(), val)) return maxes.back();
    size_t pos = std::lower_bound(maxes.begin(), maxes.end(), val, cmp) - maxes.begin();
    if (pos == maxes.size()) throw std::out_of_range("precursor not found");
    auto it = std::lower_bound(lists[pos].begin(), lists[pos].end(), val, cmp);
    if (it != lists[pos].begin()) return *std::prev(it);
    if (pos == 0) throw std::out_of_range("precursor not found");
    return maxes[pos - 1];
}
SET_TEMP T SET_BASE::successor(const T& val){
    size_t pos = std::upper_bound(maxes.begin(), maxes.end(), val, cmp) - maxes.begin();
    if (pos == maxes.size()) throw std::out_of_range("successor not found");
    auto it = std::upper_bound(lists[pos].begin(), lists[pos].end(), val, cmp);
    if (it == lists[pos].end()) throw std::out_of_range("successor not found");
    return *it;
}
SET_TEMP T SET_BASE::precursor_le(const T& val) {
    size_t p = upper_bound(val);
    return p == 0 ? T(-0X3f3f3f3f3f3f3f3f) : kth(p - 1);
}
SET_TEMP T SET_BASE::successor_ge(const T& val) {
    size_t q = lower_bound(val);
    return q == _size ? T(0X3f3f3f3f3f3f3f3f) : kth(q);
}
SET_TEMP void SET_BASE::swap(SET_BASE& o) noexcept {
    std::swap(_size, o._size), std::swap(index, o.index);
    lists.swap(o.lists), maxes.swap(o.maxes);
}

SET_TEMP struct SET_BASE::iterator {
private:
    friend SET_BASE;
    const SET_BASE* set;
    size_t pos, idx;
    iterator(const SET_BASE* st, size_t a, size_t b) : set(st), pos(a), idx(b) {}
public:
    iterator() = delete;
    T operator* () const {return set->lists[pos][idx];}
    iterator operator++ () {
        if (++idx == set->lists[pos].size()) pos++, idx = 0;
        return *this;
    }
    iterator operator-- () {
        if (--idx == -1) pos--, idx = set->lists[pos].size() - 1;
        return *this;
    }
    iterator operator++ (int) const {iterator tmp = *this; return ++(*this), tmp;}
    iterator operator-- (int) const {iterator tmp = *this; return --(*this), tmp;}
    bool check() const {return pos < set->lists.size() && idx < set->lists[pos].size();}
    size_t index() const {return set->loc(pos, idx);}
    bool operator== (const iterator& o) const {return pos == o.pos && idx == o.idx;}
    bool operator!= (const iterator& o) const {return pos != o.pos || idx != o.idx;}
};

SET_TEMP typename SET_BASE::iterator SET_BASE::begin() const noexcept
{return iterator(this, 0, 0);}
SET_TEMP typename SET_BASE::iterator SET_BASE::end() const noexcept
{return iterator(this, lists.size(), 0);}
SET_TEMP typename SET_BASE::iterator SET_BASE::find(size_t k) 
{auto [a, b] = pos(k); return iterator(this, a, b);}

#undef SET_TEMP
#undef SET_BASE

template <class T, class Cmp = std::less<T>>
using spn_set = _spn_set_base<T, Cmp, true>;
template <class T, class Cmp = std::less<T>>
using spn_multiset = _spn_set_base<T, Cmp, false>;

#endif //SPN_SET_H
signed main(){
	ios :: sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	// freopen(".in", "r", stdin);
	// freopen(".out", "w", stdout);
	int n, k;
	cin >> n >> k;
	fir(i, 1, n) cin >> a[i];
	auto check = [&](int mid) -> bool{
		fir(i, 1, n) b[i] = a[i] - mid;
		fir(i, 1, n) pre[i] = pre[i - 1] + b[i];
		int ans = 0;
		spn_multiset <int> st;
		fpr(l, n, 1){
			st.insert(pre[l]);
			ans += st.lower_bound(pre[l - 1]);
		}
		return ans < k;
	};
	int L = 0, R = 1e9, ans = 0;//找最后一个
	while(L <= R){
		int mid = (L + R) >> 1;
		if(check(mid)) L = mid + 1, ans = mid;
		else R = mid - 1;
	}
	cout << ans;
	return 0;
}

```
:::

---

### 题解 23：题解：AT_abc488_e [ABC488E] High Average Segments

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-12-13 09:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/90g55yd9

看到平均值问题，零秒想到分数规划。

如果我们能找到最大的 $L_{\max}$ 使得存在至少 $k$ 个连续子序列平均值 $<L_{\max}$，则答案为 $L_{\max}+1$。

二分 $L$，需要 check 是否存在至少 $k$ 个连续子序列平均值 $<L$。

设 $x_i=A_i-L$。一个连续子序列 $A_{l \sim r}$ 的平均值 $< L$，当且仅当 $\sum_{l \le i \le r} x_i < 0$。

设 $S_i=\sum_{j=1}^{i} x_j$，$\sum_{l \le i \le r} x_i < L$ 的条件即 $S_{l-1} > S_r$。

符合要求的子序列个数，就是 $S_0,S_1,\cdots,S_n$ 的逆序对个数。可以归并排序或树状数组求。只需要判断这个个数是否 $\ge k$ 即可。

时间复杂度 $O(n \log n \log V)$。

https://atcoder.jp/contests/abc488/submissions/81434352

---

### 题解 24：ABC488E 题解

- 作者：qiuzhouyiiii（UID 1638505）
- 发布时间：2026-12-12 21:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pvd6vl6g

看到平均数先二分答案 $X$，将 $a_i$ 都减去 $X$，符合条件的区间 $l,r$ 需要满足 $\lfloor \frac{\sum a_i}{r-l+1} \rfloor \le 0$，可以发现这个条件相当于 $\sum a_i < r-l+1$，统计这种区间的个数和 $k$ 比较即可 check。将 $a_i$ 前缀和一下为 $s_i$，条件变为 $s_r - s_{l-1} < r-l+1$，移项得 $s_r-r < s_{l-1} - (l-1)$。记 $v_i = s_i - i$，本质上是求 $v_r < v_{l-1}$ 的个数，可以对 $v$ 数组离散化后使用值域树状数组统计，本质是求逆序对。

时间复杂度 $O(n \log n \log V)$。

Code：https://atcoder.jp/contests/abc488/submissions/81455089.

---

