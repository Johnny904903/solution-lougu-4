# AT_arc223_c [ARC223C] Whole Product of Pairwise Distances

- 难度：提高+/省选−（difficulty=4）
- 标签：树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc223_c

## 题目描述

给定一个长度为 $N$ 的正整数序列 $A$。  
请计算 $\prod_{1 \leq i < j \leq N}|A_i-A_j|$ 除以 $N$ 后的余数。

每个输入包含 $T$ 组测试数据。

## 输入格式

输入按如下格式给出：

> $T$   $\mathrm{case}_1$   $\mathrm{case}_2$   $\vdots$   $\mathrm{case}_T$

每组测试数据 $\mathrm{case}_t$ 的格式为：

> $N$   $A_1$   $A_2$   $\ldots$   $A_N$

## 输出格式

输出共 $T$ 行，第 $t$ 行为第 $t$ 组测试数据的答案。

## 样例

### 样例输入 #1

```text
3
3
1 9 5
3
2 2 3
5
11 33 22 55 44
```

### 样例输出 #1

```text
2
0
3
```

## 提示

### 样例解释 1

对于第一组测试数据，$|A_1-A_2| \times |A_1-A_3| \times |A_2-A_3| = 8 \times 4 \times 4 = 128$，将其除以 $3$ 的余数为 $2$。

### 数据范围

- $1 \leq T \leq 10^5$
- $2 \leq N \leq 2 \times 10^5$
- $1 \leq A_i \leq 10^9$
- 所有测试数据中 $N$ 的总和不超过 $2 \times 10^5$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_arc223_c [ARC223C] Whole Product of Pairwise Distances

- 作者：miyachn（UID 1295276）
- 发布时间：2026-07-01 09:18
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/e61784xo

::::info[前言]
赛时没考虑用逆序对数求正负的来了lol。
::::

首先如果序列 $A$ 中有两个数模 $n$ 同余，那么答案必为 $0$。另外，若 $n$ 为合数，直接输出 $0$。
::::info[后半句的证明]
当 $n$ 为合数时，令 $p$ 为 $n$ 的任一质因子。

若 $n$ 有平方因子 $p^2 \mid n$，取 $d=p$，则 $d^{n-d}=p^{n-p}$，由于 $n-p \ge 2$，该因子含 $p^2$，故 $V = \prod_{d=1}^{n-1} d^{n-d} \equiv 0 \pmod n$。

若 $n$ 无平方因子，设 $n = p_1 p_2 \cdots p_k$（$k \ge 2$），取 $d = p_i$，则每个因子 $p_i^{n-p_i}$ 中指数 $n-p_i \ge 1$，因此 $V$ 同时含有所有质因子 $p_i$，故 $V \equiv 0 \pmod n$。

综上，合数时答案必为 $0$。 

::::

否则将序列 $A$ 升序排序。此时 $\prod_{1 \le i < j \le N}|A_i-A_j|$ 与 $\prod_{1 \le i < j \le N}(A_j-A_i)$ 相等，这样就去掉了绝对值。考虑如何处理取模的问题。我们将升序排序后的序列 $A$ 对 $n$ 取模，得到序列 $B$，容易得到一个性质：
$$\prod_{1 \le i < j \le N}(A_j-A_i) \equiv \prod_{1 \le i < j \le N}(B_j-B_i) \pmod{N}$$
此时序列 $B$ 为 $0 \sim N-1$ 的一个排列，考虑简化情况，即序列 $B$ 为 $0 \sim N-1$ 的升序排列时：
$$\prod_{1 \le i < j \le N}(B_j-B_i)= \prod_{d=1}^{N-1} d^{\,N-d}$$
根据范德蒙德行列式的性质，对于 $0 \sim N-1$ 的任意排列 $\pi$，有：
$$\prod_{0 \le i < j < N} (\pi_j - \pi_i) = (-1)^{\operatorname{inv}(\pi)} \cdot \prod_{0 \le i < j < N} (j - i)$$
其中 $\operatorname{inv}(\pi)$ 为 $\pi$ 的逆序对数。

注意到 $\prod_{i<j} (\pi_j - \pi_i) = (-1)^{\binom{N}{2}} \prod_{i<j} (\pi_i - \pi_j)$，
而 $\prod_{i<j} (j-i) = \prod_{d=1}^{N-1} d^{\,N-d}$，代入得：
$$\prod_{1 \le i < j \le N}(B_j-B_i) = (-1)^{\operatorname{inv}(B)} \cdot \prod_{d=1}^{N-1} d^{\,N-d}$$

因此，只需递推计算上式等号右边的后半部分，用树状数组求等号右边的前半部分。

总时间复杂度 $O(T N \log N)$。

::::success[AC Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=2e5+5;
ll n;
ll a[N],cnt[N],tr[N];
ll lowbit(ll x){
    return x&-x;
}
void add(ll x,ll k){
    x++;
    while(x<=n){
        tr[x]+=k;
        x+=lowbit(x);
    }
}
ll qry(ll x){
    x++;
    ll res=0;
    while(x>0){
        res+=tr[x];
        x-=lowbit(x);
    }
    return res;
}
void solve(){
    cin>>n;
    for(ll i=0;i<=n;i++) cnt[i]=0,tr[i]=0;
    for(ll i=1;i<=n;i++) cin>>a[i],cnt[a[i]%n]++;
    for(ll i=0;i<n;i++)
        if(cnt[i]>=2){
            cout<<"0"<<endl;
            return;
        }
    for(ll i=2;i*i<=n;i++)
        if(n%i==0){
            cout<<"0"<<endl;
            return;
        }
    sort(a+1,a+n+1);
    for(ll i=1;i<=n;i++) a[i]%=n;
    ll ans=1,fac=1;
    for(ll i=2;i<=n;i++){
        ans=ans*fac%n;
        fac=fac*i%n;
    }
    ll cinv=0;
    for(ll i=1;i<=n;i++){
        cinv=(cinv+i-1-qry(a[i]))%2;
        add(a[i],1);
    }
    if(!cinv) cout<<ans<<endl;
    else cout<<(n-ans)%n<<endl;
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    ll T;
    cin>>T;
    while(T--) solve();
    return 0;
}
```
::::

---

### 题解 2：题解：AT_arc223_c [ARC223C] Whole Product of Pairwise Distances

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-06-29 22:06
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/dufot2f4

看题时：这不是奶龙题嘛。

交题后：【数据删除】怎么还有一个答案。

---

求 $\prod\limits_{1\le i<j\le n}\left|a_i-a_j\right|\mod n$ 的值。

显然，如果存在两个数 $i,j$ 满足 $a_i\equiv a_j\pmod n$，则 $\left|a_i-a_j\right|\equiv0\pmod n$，此时答案一定为 $0$。

那么如果存在两个数，它们模 $n$ 后的值相同，则直接输出 $0$ 即可。

否则的话，就可以将原序列转换为一个 $0\sim n-1$ 的排列。

考虑直接计算其贡献。一般能够想到有 $n-1$ 个数对相差 $1$，有 $n-2$ 个数对相差 $2$，以此类推，故能得出答案可能为 $\prod\limits_{i=1}^{n-1}i^{n-i}\mod n$，用快速幂直接计算即可。

但如果你就这样交上去会得到 WA 9。~~不用问我是怎么知道的~~。

考虑如下情况：

```
1 2 3 9 5
```

其相当于将 `1 2 3 4 5` 中的 $4$ 增加 $5$，这导致该数于左边的数的差没有影响，但与 $5$ 的差从 $1$ 变成了 $4$。此时的答案为 $n-ans\mod n$（ans 为 $\prod\limits_{i=1}^{n-1}i^{n-i}\mod n$）。

那什么时候答案会是这种情况呢？

观察发现其与将 $a_i$ 按大小排序后再映射为对 $n$ 的余数后的**逆序对奇偶性**有关。因为每一个逆序对都会将一个差 $i$ 变为 $n-i$，因此若有奇数个逆序对，答案为 $ans-n\mod n$，否则答案为 $ans$。

然后我们统计一下将 $a_i$ 排序并映射后的逆序对个数就行了。

:::success[AC code]

有一个结论，「一个 $0\sim n-1$ 的排列的逆序对数量」的奇偶性与「$n$ 减去其置换环的个数」的奇偶性相同。不过这不是做这道题所必须的，你也可以用其他简单的方法来计算奇偶性。

为什么我用 $0\sim n-1$ 作为下标呢？因为它好写。

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=200002;
int t,n,a[N],ans,num;
bool vis[N];
inline int mypow(int a,int b)
{
	int ans=1;
	while(b)
	{
		if(b&1)ans=ans*a%n;
		a=a*a%n,b>>=1;
	}
	return ans;
}
inline void work()noexcept
{
	cin>>n,vis[0]=0,num=0;
	for(int i=0;i<n;i++)vis[i]=0,cin>>a[i];
	sort(a,a+n);
	for(int i=0;i<n;i++)a[i]%=n;
	for(int i=0;i<n;i++)
	{
		if(vis[a[i]])return putchar(48),putchar(10),void();
		vis[a[i]]=1;
	}
	ans=1;
	for(int i=1;i<n;i++)ans=ans*mypow(i,n-i)%n;
	//以下为计算逆序对奇偶性
	for(int i=0;i<n;i++)vis[i]=0;
	for(int i=0,x;i<n;i++)if(!vis[i])
	{
		num=-~num,x=i;
		while(!vis[x])vis[x]=1,x=a[x];
	}
	cout<<(n&1)==(num&1)?ans:(n-ans)%n<<endl;
}
signed main()
{
	cin>>t;
	while(t--)work();
	return 0;
}
```

:::

可恶的 arc 差点让我掉分。我与人类智慧不共戴天。

---

### 题解 3：题解：AT_arc223_c [ARC223C] Whole Product of Pairwise Distances

- 作者：TH911（UID 967959）
- 发布时间：2026-07-01 10:03
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/huc5sedm

> [题目传送门](https://www.luogu.com.cn/problem/AT_arc223_c)
>
> [神秘链接](https://www.cnblogs.com/TH911/p/-/AT_arc223_c)

# 题意分析

观察式子：

$$
\prod_{1\leq i<j\leq n}\vert a_i-a_j\vert\bmod n
$$

答案与 $a_i$ 顺序无关，不妨令 $a_1\leq a_2\leq a_3\leq\cdots\leq a_n$，那么答案就是 $\displaystyle\prod_{1\leq i<j\leq n}\left(a_j-a_i\right)\bmod n$。
发现 $\bmod n$ 比较奇怪，一般都是模一个大质数，因此从此思考，可以发现令 $a_i\leftarrow a_i\bmod n$（不改变 $a_i$ 的顺序）后 $a_i$ 一定是一个 $0\sim n-1$ 的排列。

否则如果存在相等的，答案就是 $0$，特判一下即可。

一个 $a_j-a_i<0$ 对于答案的贡献为 $-1$，记模 $n$ 后的 $a_i$ 的逆序对数量为 $k$，这部分的贡献就是 $(-1)^k$。

现在只用考虑 $a_j-a_i$ 大于 $0$ 的情况，显然是一个关于 $n$ 的式子，不妨令 $a_i=i-1$，推导得到：

$$
\begin{aligned}
\prod_{i=1}^n\prod_{j=i+1}^n(j-i)&=\prod_{i=1}^n\prod_{j=1}^{n-i}j\\
&=\prod_{i=1}^n(n-i)!
\end{aligned}
$$

树状数组求逆序对，$\mathcal O(n\log n)$。

# AC 代码

```cpp
//#include<bits/stdc++.h>
#include<algorithm>
#include<iostream>
#include<cstring>
#include<iomanip>
#include<cstdio>
#include<string>
#include<vector>
#include<cmath>
#include<ctime>
#include<deque>
#include<queue>
#include<stack>
#include<list>
using namespace std;
#define int long long
constexpr const int N=2e5;
int n,a[N+1],P,fact[N+1];
bool vis[N+1];
int qpow(int base,int n){
	int ans=1;
	while(n){
		if(n&1){
			ans=1ll*base*ans%P;
		}
		base=1ll*base*base%P;
		n>>=1;
	}
	return ans;
}
struct bit{
	int t[N+1],tag[N+1],Tag;
	
	int lowbit(int x){
		return x&-x;
	}
	void add(int x,int k){
		x++;
		while(x){
			if(tag[x]!=Tag){
				tag[x]=Tag;
				t[x]=0;
			}
			t[x]+=k;
			x-=lowbit(x);
		}
	}
	int query(int x){
		x++;
		int ans=0;
		while(x<=N){
			if(tag[x]!=Tag){
				tag[x]=Tag;
				t[x]=0;
			}
			ans+=t[x];
			x+=lowbit(x);
		}
		return ans;
	}
	void clear(){
		Tag++;
	}
}t;
main(){
	/*freopen("test.in","r",stdin);
	freopen("test.out","w",stdout);*/
	
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	
	int T;
	cin>>T;
	while(T--){
		cin>>n;
		P=n;
		for(int i=1;i<=n;i++){
			cin>>a[i];
		}
		sort(a+1,a+n+1);
		for(int i=1;i<=n;i++){
			a[i]%=n;
		}
		for(int i=0;i<n;i++){
			vis[i]=0;
		}
		bool flag=false;
		for(int i=1;i<=n;i++){
			if(vis[a[i]]){
				flag=true;
				break;
			}
			vis[a[i]]=true;
		}
		if(flag){
			cout<<0<<'\n';
			continue;
		}
		t.clear();
		int cnt=0;
		for(int i=1;i<=n;i++){
			cnt+=t.query(a[i]+1);
			t.add(a[i],1);
		}
		int ans=1;
		if(cnt%2==1){
			ans=n-1;
		}
		fact[0]=1;
		for(int i=1;i<=n;i++){
			fact[i]=1ll*fact[i-1]*i%P;
		} 
		for(int i=1;i<=n;i++){
			ans=1ll*ans*fact[n-i]%P;
		} 
		cout<<ans<<'\n';
	}
	
	cout.flush();
	
	/*fclose(stdin);
	fclose(stdout);*/
	return 0;
}
```

---

### 题解 4：题解：AT_arc223_c [ARC223C] Whole Product of Pairwise Distances

- 作者：A6n6d6y6（UID 750329）
- 发布时间：2026-07-01 19:57
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/n4hf6hk9

## 题意

[传送门](https://atcoder.jp/contests/arc223/tasks/arc223_c)

给你一个由 $n$ 个正整数组成的序列 $a_1,a_2,\cdots,a_n$。

求 $S=\prod\limits_{i=1}^{n-1}\prod\limits_{j=i+1}^n|a_i-a_j|$，答案对 $n$ 取模。

## 思路

对于 $a_1,a_2,\cdots,a_n$ 模 $n$ 的余数 $b_i$，如果它们有任意两个是相同的则显然 $S\equiv0\pmod n$，直接输出 $0$ 即可。

因为 $b_1,b_2,\cdots,b_n$ 两两不同，又因为序列的顺序不影响答案，不妨按照 $b_i$ 为关键字从小到大排序 $a_i$。

再考虑把先绝对值去掉，求 $S'=\prod\limits_{i=1}^{n-1}\prod\limits_{j=i+1}^n(a_j-a_i)$。

因为是按照 $b_i$ 为关键字排序的，所以 $b_i=i-1$，即 $b_j-b_i=j-i$。

此时有 $S'=\prod\limits_{i=1}^{n-1}\prod\limits_{j=i+1}^n(a_j-a_i)\equiv \prod\limits_{i=1}^{n-1}\prod\limits_{j=i+1}^n(b_j-b_i)S'=\prod\limits_{i=1}^{n-1}\prod\limits_{j=i+1}^n(j-i)=\prod\limits_{x=0}^{n-1}x!$，这个可以简单求出。

考虑 $S$ 和 $S'$ 的关系，可以发现当 $i<j,a_i>a_j$ 的时候，应该乘上 $a_i-a_j$，而我们计算的是 $a_j-a_i$，少了一个负号。

最终，求解满足 $i<j,a_i>a_j$ 的个数即 $a$ 中逆序对个数 $\sigma(a)$，将 $\sigma(a)$ 个负号一起作用到到答案上面，答案即为 $(-1)^{\sigma(a)}S' \bmod n$。

## 代码

代码实现时只需根据 $\sigma(s)$ 的奇偶性判断是否取反即可。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=2e5+10;
int a[maxn];
int CDQ(int l,int r){
	if(l>=r)return 0;
	int mid=(l+r)>>1,ans=CDQ(l,mid)+CDQ(mid+1,r);
	for(int i=l,j=mid+1;i<=mid&&j<=r;){
		if(a[i]<=a[j])i++;
		else ans+=mid-i+1,j++;
	}
	inplace_merge(a+l,a+mid+1,a+r+1);
	return ans;
}
void solve(){
	int n;cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i];
	sort(a+1,a+n+1,[n](int x,int y){return x%n<y%n;});
	for(int i=1;i<=n-1;i++){
		if(a[i]%n==a[i+1]%n){
			cout<<0<<'\n';
			return;
		}
	}
	int ans=(CDQ(1,n)&1?n-1:1),res=1;
	for(int i=1;i<=n-1;i++){
		res=res*i%n;
		ans=ans*res%n;
	}
	cout<<ans<<'\n';
}
signed main(){	
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	int t;cin>>t;
	while(t--)solve();
	return 0;
}
```

---

### 题解 5：题解：AT_arc223_c [ARC223C] Whole Product of Pairwise Distances

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2026-07-01 11:02
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/utctze3z

诈骗题，主要考察注意力。

注意到 $n$ 个数中如有两数模 $n$ 相等，则答案一定为 $0$，特判掉。于是问题在 $n$ 个数模 $n$ 互不相同下进行，也就是说，这些余数构成排列。当排列为升序时，不考虑快速幂复杂度显然可以线性求得（每种差的贡献），记其为 $cnt$。然后注意到每一个逆序对等同于在一对差上加一个负号，于是当逆序对为奇数时，答案为 $n-cnt$，否则即为 $cnt$。归并排序/树状数组求逆序对即可。

---

### 题解 6：题解：AT_arc223_c [ARC223C] Whole Product of Pairwise Distances

- 作者：Segment_Fenwick_Tree（UID 1827642）
- 发布时间：2026-06-29 13:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ti99bdq9

::::info[前言]
![](https://cdn.luogu.com.cn/upload/image_hosting/qo7ry878.png)

上大分！

C 漏写了一个情况赛时没调出来，只做了 AB 遗憾离场。

只会两个签到嘟嘟嘟。

好吧并不遗憾。

首次在普通 ARC 中取得上分的好成绩。
::::

# 题目大意

给你一个长度为 $n$ 的正整数序列 $a$，求：

$$
\prod_{1 \le i < j \le n}^{} |a_i-a_j|
$$

模 $n$ 的余数。

# 解题思路

首先不难发现，如果有两个数模 $n$ 的余数相等，答案就一定是 $0$。

所以这这些数模 $n$ 之后一定不相等。

所以模完 $n$ 之后得到的数一定是 $[0,n-1]$ 各一个。于是得到初版代码。

::::info[初版代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define pii pair<ll,ll>
#define dgd priority_queue<int>
#define xgd priority_queue<int,vector<int>,greater<int> >
#define fi first
#define se second
#define pbk push_back
#define all(_c) _c.begin(),_c.end()
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define per(i,a,b) for(int i=(a);i>=(b);i--)
#define nl cout << "\n"
const int INF=1e9;
const ll Inf=4e18;
const int abc=26;
const double pi=3.1415926;
int read(){
    int x=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-') f=-1;c=getchar();}
    while(c>='0'&&c<='9'){x=x*10+c-48;c=getchar();}
    return x*f;
}
ll n,x,f,ans,k;
map<ll,ll> mp;
void solve(){
    cin >> n;
    f=0;mp.clear();
    rep(i,1,n){
        cin >> x;
        mp[x%n]++;
        if(mp[x%n]>=2) f=1;
    }
    if(f) cout << 0;
    else{
        ans=k=1;
        rep(i,1,n-1){
            k=(k*i)%n;
            ans=(ans*k)%n;
        }
        cout << ans;
    }
    nl;
    return;
}
int main(){
    //ios::sync_with_stdio(false);
    //cout.tie(0),cin.tie(0);
    int t=1;
    cin >> t;
    while(t--) solve();
    return 0;
}

```
::::


但是提交上去会喜提 WA*9。

为什么？因为题目里给的是绝对值。

原本我们是用余数大的减去余数小的，但实际余数大的这个数可能比余数小的数要小，而每次这样出错会让答案反转一次，所以对这个数组按余数排序，再按实际的数统计逆序对，如果是奇数个就反转答案，做完了。

::::info[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define pii pair<ll,ll>
#define dgd priority_queue<int>
#define xgd priority_queue<int,vector<int>,greater<int> >
#define fi first
#define se second
#define pbk push_back
#define all(_c) _c.begin(),_c.end()
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define per(i,a,b) for(int i=(a);i>=(b);i--)
#define nl cout << "\n"
const int INF=1e9;
const ll Inf=4e18;
const int abc=26;
const double pi=3.1415926;
int read(){
    int x=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-') f=-1;c=getchar();}
    while(c>='0'&&c<='9'){x=x*10+c-48;c=getchar();}
    return x*f;
}
ll n,ans,a[200010],b[200010],c[200010],f,k;
map<ll,ll> mp;
ll lowbit(ll x){
    return x & -x;
}
ll query(ll x){
    ll res=0;
    while(x){
        res+=c[x];
        x-=lowbit(x);
    }
    return res;
}
void add(ll x){
    while(x<=n){
        c[x]++;
        x+=lowbit(x);
    }
    return;
}
bool cmp(int a,int b){
    return a%n<b%n;
}
ll check(){
    rep(i,1,n) c[i]=0;
    ll cnt=0;
    reverse(a+1,a+n+1);
    rep(i,1,n){
        cnt+=query(a[i]);
        add(a[i]);
    }
    return cnt;
}
void solve(){
    cin >> n;
    f=0;mp.clear();
    rep(i,1,n){
        cin >> a[i];
        mp[a[i]%n]++;
        if(mp[a[i]%n]>=2) f=1;
    }
    sort(a+1,a+n+1,cmp);
    for(int i=1;i<=n;i++){
        b[i]=a[i];
    }
    sort(b+1,b+n+1);
    for(int i=1;i<=n;i++) a[i]=lower_bound(b+1,b+n+1,a[i])-b;
    if(f) cout << 0;
    else{
        ll cnt=check();
        ans=k=1;
        rep(i,1,n-1){
            k=(k*i)%n;
            ans=(ans*k)%n;
        }
        if(cnt&1) ans=(n-ans)%n;
        cout << ans;
    }
    nl;
    return;
}
int main(){
    //ios::sync_with_stdio(false);
    //cout.tie(0),cin.tie(0);
    int t=1;
    cin >> t;
    while(t--) solve();
    return 0;
}

```
::::

---

