# AT_abc452_f [ABC452F] Interval Inversion Count

- 难度：提高+/省选−（difficulty=4）
- 标签：树状数组, 双指针 two-pointer
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc452_f

## 题目描述

给定正整数 $N$ 和 $(1,2,\ldots,N)$ 的一个排列 $P=(P_1, P_2, \ldots, P_N)$。

再给定一个整数 $K$。求满足以下两个条件的整数对 $(l, r)$ 的个数：

- $1 \le l \le r \le N$

- 序列 $(P_l, P_{l+1}, \ldots, P_r)$ 的逆序对数等于 $K$。

## 输入格式

输入从标准输入以以下格式给出：

>$N$ $K$
>
>$P_1$ $P_2$ $\ldots$ $P_N$

## 输出格式

输出满足条件的整数对 $(l, r)$ 的个数。

## 样例

### 样例输入 #1

```text
7 3
6 3 2 1 7 5 4
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
4 1
1 2 3 4
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
25 18
14 19 24 8 12 11 6 5 3 13 22 15 17 2 9 4 7 18 10 25 23 16 1 20 21
```

### 样例输出 #3

```text
3
```

## 提示

### 样例解释 1
例如，序列 $(P_1, P_2, P_3) = (6, 3, 2)$ 的逆序对数为 $3$，因此 $(l, r) = (1, 3)$ 满足条件。
此外，$(l, r) = (2, 4), (2, 5), (4, 7), (5, 7)$ 也满足条件，因此输出 5。

### 样例解释 2
$P$ 的所有连续子序列的逆序对数都为 $0$，所以不存在满足条件的 $(l, r)$，输出 0。

### 数据范围
- $1 \le N \le 5 \times 10^5$

- $0 \le K \le \frac{N(N-1)}{2}$

- $1 \le P_i \le N \quad (1 \le i \le N)$

- $P_i \ne P_j \quad (1 \le i < j \le N)$

所有输入均为整数。

## 题解（共 25 篇，已抓取 25 篇）

### 题解 1：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：ChthollyTree__（UID 788573）
- 发布时间：2026-04-07 21:10
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/r1bkc9o3

感谢这场 ABC 送我上蓝名

考虑容斥将区间逆序对为 $k$ 的数量容斥为区间逆序对数大于等于 $k$ 的数量减去区间逆序对数大于 $k$ 的数量。

这个其实是非常好维护的，开两个树状数组维护值域，枚举左端点，用双指针维护第一个满足逆序对大于 $k$ 的右端点以及第一个逆序对 $\geq k$ 的右端点，枚举过程中当左端点右移时将到两个右端点的逆序对数分别减去当前左端点这个数的贡献，并在两个树状数组中将这个数的位置 $-1$ 即可。右端点右移时同理。注意实现细节即可通过，当维护的两个右端点移动到末尾仍无法满足条件时，要将右端点设为 $n+1$。

代码：

```cpp
#include <algorithm>
#include <iostream>
#include <utility>
#include <cstring>
#include <vector>
#include <string>
#include <queue>
#include <cmath>
#include <map>
#include <set>

#define uint unsigned long long
#define c1(x) __builtin_popcount(x)
#define lowbit(x) x&-x
#define int long long
#define i128 __int128
#define db double

using namespace std;

typedef pair<int,int> pii;
typedef pair<db,db> pdd;


template<typename T>
inline void read(T &x) 
{
    x=0;
    T f=1;
    char ch=getchar();
    while(!isdigit(ch)) 
    {
        if (ch=='-') f=-1;
        ch=getchar();
    }
    while(isdigit(ch)) 
    {
        x=(x<<3)+(x<<1)+(ch-'0');
        ch=getchar();
    }
    x*=f;
}


template<typename T>
inline void write(T x) 
{
    if(x<0) 
    {
        putchar('-');
        x=-x;
    }
    if(x>9) write(x/10);
    putchar(x%10+'0');
}

const int N=5e5+10,mod=998244353;
int n,k,a[N];

struct BIT
{
    int tr[N];
    BIT(){memset(tr,0,sizeof tr);}
    void add(int x,int c)
    {
        while(x<=n)
        {
            tr[x]+=c;
            x+=lowbit(x);
        }
    }
    int sum(int x)
    {
        int res=0;
        while(x)
        {
            res+=tr[x];
            x-=lowbit(x);
        }
        return res;
    }
};

signed main()
{
    cin>>n>>k;
    for(int i=1;i<=n;i++) cin>>a[i];
    BIT b1,b2;
    int r1=0,r2=0,cnt1=0,cnt2=0,ans=0;
    for(int l=1;l<=n;l++)
    {
        if(l>1)
        {
            int v=a[l-1];
            int s1=b1.sum(v-1);
            cnt1-=s1;
            b1.add(v,-1);
            int s2=b2.sum(v-1);
            cnt2-=s2;
            b2.add(v,-1);
        }
        while(r1+1<=n&&(r1<l||cnt1<k))
        {
            r1++;
            int v=a[r1];
            int s=(r1-l)-b1.sum(v);
            cnt1+=s;
            b1.add(v,1);
        }
        while(r2+1<=n&&(r2<l||cnt2<=k))
        {
            r2++;
            int v=a[r2];
            int s=(r2-l)-b2.sum(v);
            cnt2+=s;
            b2.add(v,1);
        }
        if (r2==n&&cnt2<=k) r2=n+1;
        if (r1==n&&cnt1<k) r1=n+1;//一定要注意这两行判断，否则样例也过不了
        ans+=max(r2-r1,0LL);
        //cout<<r1<<" "<<r2<<"\n";
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 2：AT_abc452_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-04-06 13:54
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/xm0uzt10

啊啊啊啊啊啊——！赛时就差一点——！

---

对于一个序列，如果在其前面删掉一个元素，显然其逆序对数量不可能增加；同理在其后面加入一个元素，其逆序对数量也不可能减少。具有单调性！我们可以用双指针解决问题。

回忆求逆序对的过程，归并排序是麻烦且不好做的，考虑树状数组，而且是权值树状数组。

枚举 $l$，可以先通过对权值树状数组的维护找到最小的 $r$ 使得这段序列的逆序对数量 $\ge k$。这里总的时间复杂度是均摊 $O(n \log n)$ 的。

但是，问题来了——对于一个左端点 $l$，不一定只存在一个合法的右端点，也可能根本不存在合法的右端点。

不存在合法右端点是好判断的，上面不是已经有了一组 $(l,r)$ 嘛，我们判断一下当前的逆序对数量是不是 $k$ 就行了。不是 $k$ 那就不存在合法的嘛。

多个合法右端点呢？这个麻烦一些，但也还好。对于一个序列，令其 $\max$ 值为 $mx$，则若要在其后面添加数使得逆序对数量不变，当且仅当添加的数 $x \ge mx$（在本题只存在 $x > mx$，因为本题给定的是一个排列）。

咦，那不是很简单吗，我们最开始预处理一下对于任意下标 $i$ 往后能严格升序地延伸多少个位置不就行了，算答案的时候也要算上。

那不见得啊喂！因为对于这个右端点 $r$，它的值不一定是当前这个子段的 $\max$ 值呀，你往后严格升序延伸的值不一定会比这个子段的 $\max$ 大。

怎么办呢？得到这个子段的 $\max$ 值不就能解决问题了嘛！因为只要 $a_{r+1}$ 没这个子段 $\max$ 大，那 $r$ 后面就完全无法延伸了，否则就可以一直延伸（直接调用预处理值）。

而得到这个子段的 $\max$ 值也不是什么棘手的问题呀，本来就维护了一个权值树状数组，可以 $O(\log n)$ 查到当前的最大值（详见[此处](https://www.luogu.com.cn/article/8b44awu7)的【权值树状数组上二分求第 $k$ 小】部分），或者说你再同步维护一个滑动窗口单调队列不就是了。

代码一点也不难。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
using namespace std;
const int N = 5e5+5;
LL n,m,a[N],now,Ans,c[N],dp[N],cnt;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void upd(int x,LL k){while(x<=n)c[x]+=k,x+=x&-x;return;}
LL ask(int x){LL sum=0;while(x)sum+=c[x],x-=x&-x;return sum;}
LL ask_max(){
    LL now=0,cc=0;
    for(int i=20;i>=0;i--){
        if((now+(1<<i))>n)continue;
        if(cc+c[now+(1<<i)]<cnt)
            now+=(1<<i),cc+=c[now];
    }return now+1;
}
int main(){
    n=read(),m=read();
    for(int i=1;i<=n;i++)a[i]=read();
    for(int i=n;i>=1;i--)
        dp[i]=1+(a[i+1]>a[i])*dp[i+1];
    for(int l=1,r=0,R=0;l<=n;l++){
        if(l>1)upd(a[l-1],-1),now-=ask(a[l-1]),cnt--;
        while((now<m&&r<n)||(r<l))
            ++r,++cnt,now+=ask(n)-ask(a[r]),upd(a[r],1);
        if(now==m){
            if(a[r+1]>ask_max())Ans+=dp[r];
            else Ans++;
        }
    }
    cout<<Ans<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 3：AT_abc452_f [ABC452F] Interval Inversion Count 题解

- 作者：Segment_Fenwick_Tree（UID 1827642）
- 发布时间：2026-04-05 16:27
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/04a7e4n3

半个小时？我切 1600 了？我切 1600 了？我切 1600 了？

赛后 9 分钟才切出来，因此感到十分可惜，本六年级蒟蒻决定写篇题解安慰自己。附赠逆天[游记](https://www.luogu.me/article/19f9xve9)。

# 题目大意

给你一个正整数 $n$ 和一个长度为 $n$ 的排列 $P$。

设 $f(l,r)$ 为序列 $P_l,\dots,P_r$ 中的逆序对数。

求在排列 $P$ 中，有多少对 $1\le l\le r\le n$ 满足 $f(l,r) = k$。

# 解题思路
看见数对计数，考虑双指针。

直接计算 $f(l,r) = k$ 的对数并不不好计算，于是可以把 $f(l,r) = k$ 拆成 $f(l,r) \le k$ 的个数，再减去 $f(l,r) < k$ 的个数。 

先计算 $f(l,r) \le k$ 的对数，固定左端点 $l$，右端点 $r$ 不断的往右移。直到 $f(l,r) > k$，那么 $r-l$ 就是这个端点答案。再让 $l$ 右移进行下一次统计。最后将每次的答案相加。

计算完 $f(l,r) \le k$ 的对数，还要计算 $f(l,r) < k$ 的对数。

固定左端点 $l$，右端点 $r$ 不断的往右移。直到 $f(l,r) \ge k$，那么 $r-l$ 就是这个端点答案。再让 $l$ 右移进行下一次统计。最后将每次的答案相加。

本题重点在于怎么维护每次移动之后区间的逆序对个数。

看见逆序对，还要支持修改，而且排列 $P$ 值域小。考虑权值线段树。

当右指针 $r$ 移动时，将 $P_r$ 的权值加一，因为这是最后一个数，会和前面的所有比它大的数构成逆序对。所以让逆序对数加上权值数组中 $[P_r+1,n]$ 的区间和。再将 $r$ 右移。

当左指针 $l$ 移动时，将 $P_l$ 的权值减一，因为这是第一个数，会和后面的所有比它小的数构成逆序对。所以让逆序对数减去权值数组中 $[1,P_l-1]$ 的区间和。再将 $l$ 右移。

这些操作都可用线段树实现。

然后统计完两次答案一相减就是最终答案了。

具体还是看代码实现。

# 代码实现

```cpp
#include<bits/stdc++.h>
using namespace std;
//以下缺省源
#define ll long long
#define pii pair<ll,ll>
#define dgd priority_queue<int>
#define xgd priority_queue<int,vecotr<int>,greater<int> >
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
//以上缺省源

ll n,k,cnt,ans,sum,r=1,a[500001],t[2000001];

//以下线段树
void update(int u,int L,int R,int k,int d){
	if(L==R){
		t[u]+=d;
		return;
	}
	int mid=(L+R)>>1;
	if(k<=mid) update(u<<1,L,mid,k,d);
	else update(u<<1|1,mid+1,R,k,d);
	t[u]=t[u<<1]+t[u<<1|1];
	return;
}
int query(int u,int L,int R,int l,int r){
	if(l>r) return 0;
	if(L>=l&&R<=r) return t[u];
	if(R<l||L>r) return 0;
	int mid=(L+R)>>1;
	return query(u<<1,L,mid,l,r)+query(u<<1|1,mid+1,R,l,r);
}
//以上线段树
void solve(){
	cin >> n >> k;
	for(int i=1;i<=n;i++){
		cin >> a[i];
	}
    //第一轮双指针:查询<=k的数量
    //作者用的是左闭右开区间
	for(int i=1;i<=n;i++){
		while(r<=n&&cnt<=k){
			int w=query(1,1,n,a[r]+1,n);//新加的数构成的逆序对数
			if(cnt+w>k) break;//加上就超了，退出
			cnt+=w;
			update(1,1,n,a[r],1);//权值数组+1
			r++;
		}
		ans+=max(0ll,r-i);//左端点为i的答案
		if(r>i){//有数，将l右移
			cnt-=query(1,1,n,1,a[i]-1);//减去这个数构成的逆序对数
			update(1,1,n,a[i],-1);//权值数组-1
		}
	}
    
	memset(t,0,sizeof(t));
	cnt=0,r=1;
	for(int i=1;i<=n;i++){
		while(r<=n&&cnt<=k-1){
			int w=query(1,1,n,a[r]+1,n);
			if(cnt+w>=k) break;//注意第二轮是>=k的,其余同上
			cnt+=w;
			update(1,1,n,a[r],1);
			r++;
		}
		sum+=max(0ll,r-i);
		if(r>i){
			cnt-=query(1,1,n,1,a[i]-1);
			update(1,1,n,a[i],-1);
		}
	}
	cout << ans-sum;//容斥原理
    return;
}
int main(){
    ios::sync_with_stdio(false);
    cout.tie(0),cin.tie(0);
    int t=1;
    while(t--) solve();
    return 0;
}


```

此题疑似还有分治做法，各位可以尝试一下，但是比较麻烦。

---

### 题解 4：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：LJQ0808（UID 1284873）
- 发布时间：2026-04-07 15:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/iqzsxg1c

[传送门](https://www.luogu.com.cn/problem/AT_abc452_f)

# 题解

对于 $[l,r]$ 区间，固定 $l$ 指针，指针 $r$ 向右移，逆序对单调不下降；固定 $r$ 指针，指针 $l$ 向右移，逆序对单调不上升。

直接求逆序对为 $k$ 的个数不好求，则可以分别求逆序对 $\le k$ 的个数减去逆序对 $< k$ 的个数。

设当前求逆序对小于等于 $lim$ 的个数。

若 $lim<0$ 时，区间有 $0$ 个。

若 $lim\ge 0$ 时：

上面说过逆序对有单调性，则使用滑动窗口（双指针）。

在滑动窗口过程中，需要：

向右加入一个新元素 $a_r$ 时，计算它带来了多少新的逆序对。

新逆序对数等于窗口中 $> a_r$ 的元素个数，相当于窗口大小减去窗口中 $\le a_r$ 的元素个数。

一旦加入新元素后逆序对个数比 $lim$ 大了，就停止扩大。

向左移除元素 $a_l$ 时，计算它原本贡献了多少逆序对，要减去。

移除的逆序对数等于窗口中比 $a_l$ 小的元素个数。

这需要一个数据结构支持：

+ 查询 $\le x$ 的元素个数。

+ 增加/删除一个元素。

树状数组正好可以做到。

AC code:
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const int N=5e5+5;
int n;ll k;
int a[N];
int tr[N];
void init(){
	for(int i=1;i<=n;i++){
		tr[i]=0;
	}
}
int lowbit(int x){
	return x&(-x);
}
void modify(int pos,int val){
	for(int i=pos;i<=n;i+=lowbit(i)){
		tr[i]+=val;
	}
}
int query(int pos){
	if(pos<=0){
		return 0;
	}
	int res=0;
	for(int i=pos;i;i-=lowbit(i)){
		res+=tr[i];
	}
	return res;
}
ll solve(ll lim){
	if(lim<0){
		return 0;
	}
	ll ans=0,inv=0;
	int R=1;
	init();
	for(int L=1;L<=n;L++){
		if(R<L){
			R=L;
		}
		while(R<=n){
			int sz=R-L;
			int tmp=sz-query(a[R]);
			if(inv+tmp<=lim){
				inv+=tmp;
				modify(a[R++],1);
			}
			else{
				break;
			}
		}
		ans+=(R-L);
		if(L<R){
			inv-=query(a[L]-1);
			modify(a[L],-1);
		}
	}
	return ans;
}
signed main(){
	//HAPPY!
	ios_base::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	cout<<solve(k)-solve(k-1)<<"\n";
	return 0;
}
```

---

### 题解 5：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：Jason20090916（UID 702147）
- 发布时间：2026-04-07 20:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/exa6dv2j

# 题解：AT_abc452_f [ABC452F] Interval Inversion 
## 前置知识
要计算 **恰好等于** $k$ 的数量，只需计算 **恰好小于等于** $k$ 的数量减去 **恰好小于** $k$ 的数量。  
[逆序对](https://www.luogu.com.cn/problem/P1908)  
[树状数组](https://www.luogu.com.cn/problem/P3374)
## 题意
给定一个 $1 \sim N$ 的排列 $P$ 和一个整数 $K$，求有多少个连续子区间 $[l, r]$ 满足该子区间的逆序对数恰好等于 $K$。
## 思路
对于固定的右端点 $r$，当左端点 $l$ 向右移动时，区间 $[l,r]$ 的逆序对数单调不增（去掉最左边的元素，逆序对只减不增）。  
对于固定的左端点 $l$，当右端点 $r$ 向右移动时，区间 $[l,r]$ 的逆序对数单调不减（加入新元素，逆序对只增不减）。  
一个最大区间 $[l, r]$ 对区间个数的贡献为 $r - l + 1$。  
那么我们可以双指针处理一个序列内逆序对数恰好小于等于 $k$ 时的区间个数，设为 $f(k)$。  
因此，对于每个固定的 $l$，我们可以找到最大的 $r$ 使得 $[l,r]$ 的逆序对数 $\le k$。
则答案为 $f(k) - f(k - 1)$。
## 时间复杂度
每个数最多被加入树状数组一次，总复杂度 $O(n \log n)$。
## 代码
```cpp
#include<bits/stdc++.h>
#define ll long long
#define pii pair<int, int>
#define fi first
#define se second
#define int long long
using namespace std;

const int MAXN = 5e5 + 9;
int n, k, p[MAXN];
struct FWT {
	int t[MAXN];
	inline int lowbit(int x) {
		return x & (-x);
	}
	void init() {
		memset(t, 0, sizeof(t));
	}
	void add(int x, int v) {
		while(x <= n) {
			t[x] += v;
			x += lowbit(x); 
		}
	}
	int query(int x) {
		int res = 0;
		while(x) {
			res += t[x];
			x -= lowbit(x);
		}
		return res;
	}
}fwt;
int f(int k) {
	if(k < 0) return 0;
	fwt.init();
	int l = 1, r = 0, now = 0, ans = 0;
	for(; l <= n; l++) {
		while(r + 1 <= n) {
			int nxt = p[r + 1], tmp = r - l + 1 - fwt.query(nxt);
			if(tmp + now <= k) {
				r++;
				now += tmp;
				fwt.add(nxt, 1);
			}
			else break;
		}
		ans += (r - l + 1);
		now -= fwt.query(p[l] - 1);
		fwt.add(p[l], -1);
	}
	return ans;
}
void solve() {
	cin >> n >> k;
	for(int i = 1; i <= n; i++) cin >> p[i];
	cout << f(k) - f(k - 1) << '\n';
	return;
}

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	solve();
 	return 0;
}

```
本文使用 Gen AI 进行表达上的修改。

---

### 题解 6：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：IcyDragon（UID 1178907）
- 发布时间：2026-04-07 12:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ic9pti05

## 思路

维护一个滑动窗口，记录区间 $[l,r]$ 内的逆序对数量。

- 当元素 $P_{r+1}$ 进入时，答案会增加窗口中比 $P_{r+1}$ 大的元素个数；
- 当元素 $P_l$ 离开窗口时，答案会减少窗口中比 $P_l$ 小的元素个数。

可以用树状数组来维护窗口中的元素。

#### 注意事项

- **要开 `long long`，别开少了**；
- 可能需要卡常。

## 代码

[记录](https://atcoder.jp/contests/abc452/submissions/74726279)

```cpp
#include<iostream>
#include<cstring>
#ifdef LOCAL
#define getchar_unlocked _getchar_nolock
#define putchar_unlocked _putchar_nolock
#endif
using namespace std;

typedef long long lld;

struct BIT{
	lld t[500010];
	int n;
	void clear(){
		memset(t,0,sizeof t);
	}
	inline int lowbit(int x){
		return x & -x;
	}
	void add(int x,lld k){
		for(; x <= n; x += lowbit(x)){
			t[x] += k;
		}
	}
	lld query(int x){
		lld s = 0;
		for(; x >= 1; x -= lowbit(x)){
			s += t[x];
		}
		return s;
	}
}t;
int a[500100],n;

template <typename Type = int>
Type read(){
	Type s=0,f=1;
	int c = getchar_unlocked();
	for(; !isdigit(c); c = getchar_unlocked()){
		if(c == '-'){
			f = -1;
		}
	}
	for(; isdigit(c); c = getchar_unlocked()){
		s = s*10+c-'0';
	}
	return s * f;
}
template<typename Type>
void write(Type i){
	if(i < 0){
		putchar_unlocked('-');
		i = -i;
	}
	if(i > 9){
		write(i/10);
	}
	putchar_unlocked((i%10)+'0');
}
lld get(lld k){
	if(k < 0){
		return 0;
	}
	t.n = n;
	t.clear();
	lld ans=0,s=0,r=0,_t;
	for(lld l = 1; l <= n; l++){
		while(r < n){
			_t = r-l+1-t.query(a[r+1]);
			if(s+_t > k){
				break;
			}
			s += _t;
			t.add(a[++r],1);
		}
		ans += r-l+1;
		s -= t.query(a[l]-1);
		t.add(a[l],-1);
	}
	return ans;
}

int main(){
	lld k;
	n=read();k=read<lld>();
	for(int i = 1; i <= n; i++){
		a[i] = read();
	}
	write(get(k)-get(k-1));
	return 0;
}
```

---

### 题解 7：F 题好，G 题坏。还有 ARC 也坏

- 作者：long__long（UID 1164409）
- 发布时间：2026-04-06 01:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ca9xei0a

听说 FG 都很板，但是 G 题的板子我不会（）

本来不想写题解的，但是 AT 第一次上青还是纪念一下。

注意到固定区间左端点的话逆序对数量一定是随着右端点向右单调不降的，于是便可以想到双指针（或者这题叫三指针）。

左指针（指向左端点）向右扫的同时我们维护两个右指针，一个指向最左边的使逆序对数不小于 $K$ 的右端点，第二个指向最左边的使逆序对数大于 $K$ 的右端点。每次将答案加上两个端点的距离之差即可。

动态维护逆序对数用权值树状数组很容易做到，因为我们每次都是从最左边删除数或最右边添加数，只需要查询有多少个数小于或大于删除或添加的数即可。

代码很好写。就是注意一下不要让右端点小于左端点了。~~没错我就因为这个吃两发罚时。~~

---

### 题解 8：[Solution]「ABC452-F」Interval Inversion Count

- 作者：MindOnFeet_（UID 1784986）
- 发布时间：2026-04-04 21:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1mctmrxp

对于每个左端点 $l$，令：
- $R_{1_l}$ 为最小的 $r$ 使得区间 $[l,r]$ 的逆序对数 $\ge k$，若不存在则设为 $n+1$。
- $R_{2_l}$ 为最小的 $r$ 使得区间 $[l,r]$ 的逆序对数 $>k$，若不存在则设为 $n+1$。

显然，以 $l$ 为左端点且逆序对数恰好为 $k$ 的右端点 $r$ 的范围是：
$$R_{1_l} \le r < R_{2_l}$$

因此答案为：
$$\sum_{l=1}^n\bigg(R_{2_l}-R_{1_l}\bigg)$$

以 $R_{1_l}$ 为例，我们思考一下怎么求。

考虑双指针维护区间 $[l,r]$ 的逆序对数。

当扩展右指针时，新加入元素 $x=a_{r+1}$。可以用树状数组求区间内 $\le x$ 的数量，再用区间长度减去。逆序对计数器增加相应的数量。

同理，移动左指针时，要删除元素 $x=a_l$。与当前区间右侧比它小的元素构成逆序对，同样也可以用树状数组计数。

这样就可以很高效的解决此题。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+5;
int n,k,a[N],bit[N],r1[N],r2[N],ans;
// 树状数组
int lowbit(int x){return x&(-x);}
void update(int x,int v){while(x<=n) bit[x]+=v,x+=lowbit(x);}
int query(int x){int res=0; while(x) res+=bit[x],x-=lowbit(x); return res;}
// 计算两个数组
void calc(int k,int *R){
    if(!k){ // 如果 k 为 0，最小的满足要求的就是本身。
        for(int i=1;i<=n;i++) R[i]=i; 
        return;
    }
    int r=0,cnt=0;
    memset(bit,0,sizeof bit);
    for(int l=1;l<=n;l++){ 
        if(r<l) r=l-1;
        // 加入一个新的元素
        while(r+1<=n&&cnt<k){
            r++;
            int x=a[r],sum=(r-l)-query(x);
            cnt+=sum,update(x,1);
        }
        // 记录答案
        if(cnt>=k) R[l]=r;
        else R[l]=n+1;
        // 删除一个元素
        if(l<=r){
            int x=a[l],sum=query(x-1);
            cnt-=sum,update(x,-1);
        }
    }
}
signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n>>k;
    for(int i=1;i<=n;i++) cin>>a[i];
    calc(k,r1),calc(k+1,r2);
    for(int i=1;i<=n;i++) ans+=r2[i]-r1[i];
    cout<<ans;
    return 0;
}
```

---

### 题解 9：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：ZhangShao111（UID 2082156）
- 发布时间：2026-04-07 19:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2ui81hu4

# 题面

## [Interval Inversion Count](https://atcoder.jp/contests/abc452/tasks/abc452_f)

### 问题描述

给定一个正整数 $N$ 和一个由 $1 , 2 , \dots , N$ 组成的排列 $P = (P _ 1 , P _ 2 , \dots , P _ N)$。

给定一个整数 $K$。求满足以下两个条件的整数对 $(l , r)$ 的数量。
- $1 \le l < r \le N$
- 子序列 $(P _ l , P _ {l + 1} , \dots , P _ r)$ 的逆序数等于 $K$。

### 约束条件

- $1 \le N \le 5 \times 10 ^ 5$
- $0 \le K \le \frac{N(N - 1)}{2}$
- $1 \le P _ i \le N$（$1 \le i \le N$）
- $\forall 1 \le i < j \le N , P _ i \neq P _ j$
- 所有输入值为整数。

### 输入

标准输入按以下格式给出：

$N$ $K$
$P _ 1$ $P _ 2$ $\dots$ $P _ N$

### 输出

输出满足条件的区间 $(l , r)$ 的个数。

# 思路

观察逆序数为 $K$ 的区间的分布规律，并非绝对单调性，但注意到逆序数为 $K$ 的区间个数等于总区间个数减逆序数小于与大于 $K$ 的区间个数之和。而两者皆有绝对单调性，所以使用双指针套树状数组来解决这两个子问题。

求解逆序数小于 $K$ 的区间个数，对每个左端点 $l \in [1 , n]$，遍历找出最后一个 $r$ 使得逆序数小于 $K$，并记录答案。大于则同理，对每个左端点 $l \in [1 , n]$，同样遍历找出第一个 $r$ 使得逆序数大于 $K$，并记录答案。

双指针时间复杂度 $O(n)$，树状数组时间复杂度 $O(\log n)$，总复杂度 $O(n \log n)$。

# 代码

```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=1e6+5;
int p[maxn];
int n,k;
int d[maxn];
int lowbit(int x){
	return x&(-x);
}
void update(int pos,int x){
	for(;pos<=n;pos+=lowbit(pos)){
		d[pos]+=x;
	}
}
int query(int pos){
	int res=0;
	for(;pos;pos-=lowbit(pos)){
		res+=d[pos];
	}
	return res;
}
int smaller(){
	if(k==0) return 0;
	int l=1,r=1,tot=0,ans=0;
	update(p[1],1);
	while(r<n){
		if(tot>=k) break;
		r++;
		tot+=r-l-query(p[r]);
		update(p[r],1);
	}
	if(tot>=k){
		update(p[r],-1);
		tot-=r-l-query(p[r]);
		r--;
	}
	ans+=r;
	while(l<n){
		if(l==r){
			r++;
			tot+=r-l-query(p[r]);
			update(p[r],1);
		}
		update(p[l],-1);
		tot-=query(p[l]);
		l++;
		while(r<n){
			if(tot>=k) break;
			r++;
			tot+=r-l-query(p[r]);
			update(p[r],1);
		}
		if(tot>=k){
			update(p[r],-1);
			tot-=r-l-query(p[r]);
			r--;
		}
		ans+=r-l+1;
	}
	return ans;
}
int bigger(){
	for(int i=1;i<=n;i++){
		d[i]=0;
	}
	int l=1,r=1,tot=0,ans=0;
	update(p[l],1);
	while(r<n){
		if(tot>k) break;
		r++;
		tot+=r-l-query(p[r]);
		update(p[r],1);
	}
	if(tot<=k) return 0;
	ans+=n-r+1;
	while(l<n){
		update(p[l],-1);
		tot-=query(p[l]);
		l++;
		while(r<n){
			if(tot>k) break;
			r++;
			tot+=r-l-query(p[r]);
			update(p[r],1);
		}
		if(tot<=k) return ans;
		ans+=n-r+1;
	}
	return ans;
}
void solve(){
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>p[i];
	}
	cout<<n*(n+1)/2-smaller()-bigger()<<"\n";
}
signed main(){
	int t=1;
	while(t--){
		solve();
	}
	return 0;
}
```

---

### 题解 10：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：miller2014（UID 1490150）
- 发布时间：2026-04-07 18:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/k2f4ufkx

# 1 具体思路
首先设 $f(l,r)$ 表示序列 $(P_l,P_{l+1},...,P_r)$ 的逆序对数量，易证：
- $f(l,r) \ge f(l+1,r)$
- $f(l,r) \ge f(l,r-1)$
- $f(l,r) \le f(l-1,r)$
- $f(l,r) \le f(l,r+1)$

接着设 $F(k)$ 表示满足 $f(l,r) \ge k$ 的 $l,r$ 的数量。那么答案即为 $F(k)-F(k-1)$。

对于 $F(k)$，我们可以用滑动窗口来解决这个问题。枚举每一个 $l$，计算最大的 $r$ 满足 $f(l,r) \le k$。那么每次的 $r-l$ 的和就是答案。

接下来的问题就是如何判断加入一个点 $i$ 后的逆序对数量了。设原先有 $x$ 对逆序对，则加入点 $i$ 后就会增加原序列中权值在 $[a_i+1,N]$ 的点的数量。所以只需要找一个维护单点修区间查的数据结构即可。这里使用线段树。

时间复杂度 $O(n \log n)$。
# 2 代码
::::info[代码]
```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+5;
int p[N];
namespace code//线段树
{
	int n,x,y,k,w,a[N]={0};
	char op;
	struct node
	{
		int l=0,r=0,v=0,len=0,lazy=0;
	}t[N<<2];
	void pushup(int p)
	{
		t[p].v=t[p<<1|1].v+t[p<<1].v;
	}
	void pushdown(int p)
	{
		if(t[p].lazy)
		{
			t[p<<1|1].lazy+=t[p].lazy; 
			t[p<<1].lazy+=t[p].lazy;
			t[p<<1|1].v+=t[p<<1|1].len*t[p].lazy;
			t[p<<1].v+=t[p<<1].len*t[p].lazy;
			t[p].lazy=0;
		}
	}
	void build(int p,int l,int r)
	{
		t[p].l=l,t[p].r=r,t[p].len=r-l+1;
		if(l==r)t[p].v=a[l];
		else build(p<<1,l,(l+r)>>1),build(p*2+1,((l+r)>>1)+1,r),pushup(p);
	}
	int qv(int p,int l,int r)
	{
		if(t[p].l>=l&&t[p].r<=r)return t[p].v;
		pushdown(p);
		if(t[p].l>r||t[p].r<l)return 0;
		int mid=t[p].l+t[p].r>>1;
	    int ans=0;
	    if(l<=mid)ans+=qv(p<<1,l,r);
	    if(r>mid)ans+=qv(p<<1|1,l,r);
	    return ans;
	}
	void _(int p,int l,int r,int y)
	{
		if(t[p].l>=l&&t[p].r<=r)
		{
			t[p].lazy+=y;
			t[p].v+=t[p].len*y;
		}
		else
		{
			pushdown(p);
			int mid=(t[p].l+t[p].r)>>1;
			if(l<=mid)_(p*2,l,r,y);
			if(r>mid)_(p*2+1,l,r,y);
			pushup(p);
		}
	}
}
int F(int k)//计算满足 f(l,r) <= k 的 l,r 的数量
{
	int x=0,ttt,res=0;
	for(int l=1,r=1;l<=code::n;l++)
	{
		r=max(l,r),ttt=code::qv(1,p[r],code::n);
		while(r<=code::n&&x+ttt<=k)x+=ttt,r++,code::_(1,p[r-1],p[r-1],1),ttt=code::qv(1,p[r],code::n);
		res+=(r-l),x-=code::qv(1,1,p[l]-1),code::_(1,p[l],p[l],-1);
//		cout<<l<<" "<<r<<" "<<x<<" "<<res<<"\n";
	}
	return res;
}
signed main()
{
    cin>>code::n>>code::k;
    for(int i=1;i<=code::n;i++)cin>>p[i];
    code::build(1,1,code::n);
    cout<<F(code::k)-((bool)code::k)*F(code::k-1);
}
```
::::

---

### 题解 11：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：Lele_Programmer（UID 961972）
- 发布时间：2026-04-07 07:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b5ntauu8

# AT_abc452_f 题解

简单题，赛时 $8$ 分钟不到就切了。

## 思路

求逆序对数量恰好为 $K$ 的区间数量。

不难发现，如果右端点固定，那么随着左端点向右收缩，逆序对数量是单调不增的，所以我们自然想到：找到逆序对数量 $\le K$ 的最大值的出现位置，以及 $< K$ 的最大值的出现位置，两者相减，就是该右端点对答案的贡献。而找到这两个位置也是简单的，直接双指针扫一下即可。逆序对的维护方式也很经典，树状数组即可完成。

注意特判 $K=0$ 的情况。

## 代码

```cpp
int n,k,ans;
int p[N];
BIT<int> tr(N),tr2(N);
int fir[N],las[N];

i32 main() {
    read(n,k);
    _rep(i,1,n) read(p[i]);
    if (!k) {
        _rep(l,1,n) {
            int r=l;
            while (r+1<=n && p[r+1]>=p[r]) r++;
            ans+=(r-l+2)*(r-l+1)/2;
            l=r;
        }
        write(ans);
        return 0;
    }
    int l=1,cur=0;
    _rep(r,1,n) {
        cur+=tr.query(N-1)-tr.query(p[r]);
        tr.modify(p[r],1);
        while (cur>k) {
            cur-=tr.query(p[l]-1);
            tr.modify(p[l],-1);
            l++;
        }
        fir[r]=l;
    }
    l=1,cur=0;
    _rep(r,1,n) {
        cur+=tr2.query(N-1)-tr2.query(p[r]);
        tr2.modify(p[r],1);
        while (cur>=k) {
            cur-=tr2.query(p[l]-1);
            tr2.modify(p[l],-1);
            l++;
        }
        las[r]=l;
    }
    int ans=0;
    _rep(i,1,n) ans+=las[i]-fir[i];
    write(ans);
    return 0;
}
```

---

### 题解 12：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：White_Chocolate（UID 558747）
- 发布时间：2026-04-07 07:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dj7xgr0d

题目要求连续子段的逆序对数**恰好**为 $K$ 的子段数，不妨先考虑逆序对数**至多**为 $K$ 怎么做。我们发现子段逆序对数量有以下的性质：

- 向右拓展子段，逆序对数量只会增加或不变。
- 向左拓展子段，逆序对数量只会减少或不变。

因此可以使用双指针去维护当前子段的逆序对数不超过 $K$。至于怎么求一个段的逆序对数，可参考 [P1908 逆序对](https://www.luogu.com.cn/problem/P1908)，即用树状数组维护并计算小于当前值 $P_i$ 的数量，这里就不再赘述。

有了至多为 $K$ 的答案，再用相同的方法求至多为 $K-1$ 的答案，相减即可。

:::info[参考代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e6+10;
int a[N],n,m;
int tr[N];
int lowbit(int pos){return pos&-pos ;}
void add(int pos,int val){for(;pos<=n;tr[pos]+=val,pos+=lowbit(pos));}
int query(int pos){int res=0;for(;pos;res+=tr[pos],pos-=lowbit(pos));return res;}
int solve(int lim){
	int res=0,tmp=0,l=1;
	for(int i=1;i<=n;i++)
		tr[i]=0;
	for(int i=1;i<=n;i++){
		tmp+=((i-l)-query(a[i]));
		add(a[i],1);
		for(;tmp>lim;tmp-=query(a[l]-1),add(a[l],-1),l++);
		res+=(i-l+1);
	}
	return res;
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++)
		cin>>a[i];
	if(m==0)
		return cout<<solve(m),0;
	cout<<solve(m)-solve(m-1);
	return 0;
}
```
:::

---

### 题解 13：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：FaILuReG_Bot（UID 486677）
- 发布时间：2026-04-07 21:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uxzqnvao

一个很自然的想法是去转化这个问题。

记 $\operatorname{F}(i)$ 为满足区间内逆序对数**不小于** $i$ 的区间个数，则答案为 $\operatorname{F}(K) - \operatorname{F}(K + 1)$。

对于 $\operatorname{F}(i)$ 容易使用树状数组 + two pointer 维护。

部分写法可能要特判 $0$ 边界。

时间复杂度为 $O(n \log n)$。

[Code](https://atcoder.jp/contests/abc452/submissions/74694668)

---

### 题解 14：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：zyk_mod998244353（UID 962682）
- 发布时间：2026-04-07 18:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j11lwzcq

# 题意

给定一个序列，求有多少个区间的逆序对数量等于 $k$。

# 思路

考虑简化条件，求有多少个区间逆序对数量大于等于 $k$，记作 `solve(k)`。可以使用双指针，对于每一个 $l$ 求出最小的 $r$，答案累加为 $n-r+1$。移动指针的过程可以用树状数组维护。

最后答案就是 `solve(k)-solve(k+1)`。总时间复杂度 $O(n \log n)$。

# 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define lowbit(x) ((x)&-(x))
const ll MAXN=5e5+55;
ll n,k;
ll a[MAXN],bit[MAXN];
inline void update(const ll &q,const ll &c){
    for(ll i=q;i<=n;i+=lowbit(i)) bit[i]+=c;
    return;
}
inline ll query(const ll &q){
    ll res=0;
    for(ll i=q;i;i-=lowbit(i)) res+=bit[i];
    return res;
}
inline ll solve(const ll &k){
    ll l=1,r=1,res=0,ans=0;
    memset(bit,0,sizeof(bit));
    update(a[1],1);
    while(l<=n&&r<=n){
        if(l>r){
            update(a[++r],1);
            res+=query(n)-query(a[r]);
        }
        else if(res>=k){
            ans+=n-r+1;
            res-=query(a[l]-1);
            update(a[l++],-1);
        }
        else if(r<n){
            update(a[++r],1);
            res+=query(n)-query(a[r]);
        }
        else break;
    }
    return ans;
}
int main(){
    cin>>n>>k;
    for(ll i=1;i<=n;i++) cin>>a[i];
    cout<<solve(k)-solve(k+1);
    return 0;
}
```

---

### 题解 15：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：Tiger_Rory（UID 680295）
- 发布时间：2026-04-07 19:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1m0u7nll

直接算 $k$ 的答案处理边界啥的太麻烦，于是只好采取了 $[1,k]$ 的答案减掉 $[1,k-1]$ 的答案的方法。

维护一个连续区间，考虑双指针。固定左指针，每次右指针右移算答案，若超过 $k$ 就停止。左指针移动时把其原先对答案的影响扣除即可。用树状数组很容易维护。

```cpp
#include <bits/stdc++.h>
#define int long long
#define rep(i, a, b) for(int i = (a); i <= (b); i++)
#define bck(i, a, b) for(int i = (a); i >= (b); i--)
using namespace std;
/*------------------------------------------*/
template<typename Ty> inline void rd(Ty &x) {
   char c = getchar(); x = 0; Ty b = 1;
   for(; !isdigit(c); c = getchar()) if(c == '-') b = -1;
   for(; isdigit(c); x = (x << 3) + (x << 1) + c - '0', c = getchar());
   return x *= b, void();
}
template<typename Ty> inline void wt(Ty x) {
   int top = 0, sk[70]; if(x < 0) putchar('-'), x = -x;
   do { sk[++top] = x % 10, x /= 10; } while(x);
   while(top) putchar(sk[top--] ^ 48); return;
}
template<typename Ty> inline void cmax(Ty &x, Ty y) {return (void)(x < y ? x = y : 0); }
template<typename Ty> inline void cmin(Ty &x, Ty y) {return (void)(x > y ? x = y : 0); }
inline void fast() { cin.tie(0) -> sync_with_stdio(false), cout.tie(0); return; }
/*-------------------------------------------------------------------------------------*/
const int N = 5e5 + 5; 
int n, ks, a[N], pre[N], suf[N], cnt, ans; 
int lowbit(int i) {return (i & -i);}
void upd(int o, int x, int v) {
    if(o == 1) while(x <= n) pre[x] += v, x += lowbit(x); 
    else while(x <= n) suf[x] += v, x += lowbit(x); 
    return; 
} 
int qry(int o, int x) {
    int ret = 0; 
    if(o == 1) while(x) ret += pre[x], x -= lowbit(x); 
    else while(x) ret += suf[x], x -= lowbit(x); 
    return ret; 
} //保留了一点原先的痕迹，请忽略suf数组
int solve(int k) { 
    if(k < 0) return 0; 
    memset(pre, 0, sizeof(pre)); 
    cnt = 0, ans = 0; 
    for(int l = 1, r = 0; l <= n; l++) {
        while(r < n) {
            int tmp = r - l + 1 - qry(1, a[r + 1]); 
            if(tmp + cnt > k) break; 
            cnt += tmp, r++; 
            upd(1, a[r], 1); 
        }
        ans += r - l + 1; 
        cnt -= qry(1, a[l] - 1); 
        upd(1, a[l], -1); 
    } 
    return ans; 
}             
signed main() {
    rd(n), rd(ks); 
    rep(i, 1, n) rd(a[i]);  
    wt(solve(ks) - solve(ks - 1)); 
    return 0;
}
```

---

### 题解 16：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-04-07 18:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zcqwdip2

考虑双指针，因为随着 $r$ 增加，$[l,r]$ 的逆序对数量单调不减；$l$ 增加，$[l,r]$ 的逆序对数量单调不增。

不过直接维护数量 $=k$ 不好维护，考虑维护数量 $\ge k$ 的情况，再用数量 $\ge k$ 的情况减去 $\ge k-1$ 的情况。

一个显然的事情：使用树状数组或线段树维护区间逆序对数量。

对于一个数 $a_x$，其贡献是所有 $a_y>a_x,y<x$ 的 $y$。

按顺序插入可以消掉 $y<x$ 条件。


```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int maxn=5e5+10;
struct segt{
    int l,r,sum;
}t[maxn*4];
int a[maxn];
#define ls id<<1
#define rs id<<1|1
void up(int id){t[id].sum=t[ls].sum+t[rs].sum;}
void build(int id,int l,int r){
    t[id]={l,r,0};
    if(l==r)return;
    int mid=(l+r)>>1;
    build(ls,l,mid);
    build(rs,mid+1,r);
    // up(id);
}
void update(int id,int pos,int val){
    if(t[id].l>pos||t[id].r<pos)return;
    if(t[id].l==t[id].r&&t[id].l==pos){
        t[id].sum+=val;
        return;
    }
    update(ls,pos,val);
    update(rs,pos,val);
    up(id);
}
int query(int id,int l,int r){
    if(t[id].l>r||t[id].r<l)return 0;
    if(l<=t[id].l&&t[id].r<=r)return t[id].sum;
    return query(ls,l,r)+query(rs,l,r);
}
int solve(int n,int K){
    if(K<0)return 0;// 这一个非常重要，不然会 ~50 AC
    build(1,1,n);// build & clear
    int l=1,r=1,cnt=0,ans=0;
    for(;l<=n;){
        if(r<l)r=l;
        while(r<=n&&cnt+query(1,a[r]+1,n)<=K){
            cnt+=query(1,a[r]+1,n);
            update(1,a[r],1);// add
            r++;
        }
        ans+=r-l;
        cnt-=query(1,1,a[l]-1);
        update(1,a[l],-1);// del
        l++;
    }
    return ans;
}
signed main() 
{
    int n,k,ans=0;
    cin>>n>>k;
    for(int i=1;i<=n;i++)cin>>a[i];
    cout<<solve(n,k)-solve(n,k-1);
    return 0;
}

```

---

### 题解 17：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：Re_FYCCCCTA（UID 923403）
- 发布时间：2026-04-05 08:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6p7304n4

[AT_abc452_f Interval Inversion Count](https://atcoder.jp/contests/abc452/tasks/abc452_f)

---

考虑对每个右端点 $R$ 维护其左端点可能的位置。会发现随着左端点的左移，区间的逆序对数是**单调不减的**。于是合法的左端点是一段区间，并且随着右端点右移，左端点的可能区间也不会向左移。因而考虑使用**双指针**维护。

我们使用双指针维护 $l_1$ 表示第一个使得 $[l_1,R]$ 内逆序对数 $\le k$ 的位置；$l_2$ 表示最后一个使得 $[l_2,R]$ 内逆序对数 $< k$ 的位置，则对于这个 $R$，其合法左端点区间为 $[l_1,l_2-1]$。各开一个树状数组维护即可。

---

[代码](https://atcoder.jp/contests/abc452/submissions/74700967)

---

### 题解 18：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-04-07 14:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dkwqbtqq

注意到对于每个合法区间的右端点 $r$，其对应的左端点 $l$ 必定在一段区间 $[l_1,l_2]$ 之间，且 $l_1,l_2$ 单调不降。

用两个双指针分别维护 $l_1,l_2+1$，也就是区间 $[l_1,r]$ 的逆序对个数 $\le k$，区间 $[l_2+1,r]$ 的逆序对个数 $<k$。

逆序对个数可以用树状数组维护。时间复杂度 $O(n \log n)$。

:::success[AC code]
```cpp
const int N=5e5+8;
int n,k;
int p[N];
int ans,cntl,cntr;
int lowbit(int x) {
	return x&(-x);
}
struct BIT
{
	int c[N];
	void update(int pos,int val) {
		for(int i=pos;i<=n;i+=lowbit(i))
			c[i]+=val;
	}
	int query(int pos) {
		int res=0;
		for(int i=pos;i;i-=lowbit(i))
			res+=c[i];
		return res;
	}
}tl,tr;
signed main()
{
	n=read();k=read();
	for(int i=1,x,l=1,r=1;i<=n;i++)
	{
		p[i]=read();
		cntl+=tl.query(n)-tl.query(p[i]);tl.update(p[i],1);
		while(l<=i&&cntl>k) cntl-=tl.query(p[l]-1),tl.update(p[l++],-1);
		cntr+=tr.query(n)-tr.query(p[i]);tr.update(p[i],1);
		while(r<=i&&cntr>=k) cntr-=tr.query(p[r]-1),tr.update(p[r++],-1);
		//cout<<i<<" "<<l<<" "<<r<<" "<<" "<<cntl<<" "<<cntr<<'\n';
		ans+=r-l;
	}
	cout<<ans<<"\n";
	return 0;
} 
```
:::

---

### 题解 19：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：ExoplanetaryMigrate（UID 1424067）
- 发布时间：2026-04-07 15:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/r31n2sra

看上去不好做。考虑放宽限制：求出逆序对大于或等于 $k$ 的子区间个数。这样就能转化为求出逆序对大于或等于 $k$ 的子区间个数减去逆序对大于或等于 $k+1$ 的子区间个数了。

考虑双指针，固定左端点，右端点移动时用权值树状数组维护当前逆序对个数，当当前逆序对数小于 $k$ 时移动右端点 $r$，不能移动时的贡献就是 $n-r+1$。移动左指针时记得撤销左端点的修改。

然后跑两遍就行了。

[Submission](https://atcoder.jp/contests/abc452/submissions/74684021)

---

### 题解 20：什么？还有 F ？

- 作者：anke2017（UID 1076971）
- 发布时间：2026-04-04 22:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8x5vc6fe

我们容易发现区间逆序对随着 $l$ 固定，$r$ 增加的时候，逆序对数单调不降。这显然是双指针的形式。

什么？如何维护增加（删除）一个数之后的逆序对数？这还不简单，我们只需要统计有几个数的值比当前插入的数大（删除同理），并支持插入一个数，上树状数组即可。没什么好说的。

---

### 题解 21：【双指针、树状数组】ABC452F

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-04-04 21:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n2usjjj9

# 【双指针、树状数组】ABC452F

## 简要题意

给定一个 $1 \sim N$ 的排列 $P$ 和一个整数 $K$。需要求出满足子段 $(P_\ell, P_{\ell+1}, \dots, P_r)$ 的**逆序数**恰好等于 $K$ 的区间 $[\ell, r]$ 的个数。

$N \le 2 \times 10^5, 0 \le K \le \frac{N(N-1)}{2}$。

## 思路分析

我们可以发现一个关键性质：对于固定的右端点 $r$，随着左端点 $l$ 的右移，子段的逆序数一定会单调不增。

另外，计算逆序数恰好为 $K$ 的区间数可以转化为逆序数 $\le K $ 和 $\le K - 1$ 的区间的个数之差，这样转化之后问题一般会好写一些。

对于求解逆序数 $\le K $ 的区间的个数，我们可以使用双指针维持一个窗口 $[\ell, r]$，固定右端点 $r$，不断向右移动。当当前窗口 $[\ell, r]$ 内的逆序数大于 $K$ 时，右移左端点 $\ell$，直到窗口内的逆序数 $\le K$。此时，以 $r$ 为右端点且逆序数 $\le K$ 的合法左端点共有 $r - \ell + 1$ 个（即区间 $[\ell, r], [\ell+1, r], \dots, [r, r]$）。

在窗口滑动的过程中，我们需要快速计算增加或删除一个元素对当前窗口逆序数的影响：

- 加入 $P_r$：新增逆序数 = 当前窗口中比 $P_r$ 严格大的元素个数。
- 删除 $P_\ell$：减少逆序数 = 当前窗口中比 $P_\ell$ 严格小的元素个数。

由于 $P$ 是一个排列，数值范围在 $[1, N]$，我们可以无需离散化，直接使用树状数组来维护当前窗口内数值的出现次数。每加入或删除一个数时，查询和修改的时间复杂度均为 $O(\log N)$，每个数至多加入和删除各 $1$ 次，总复杂度为 $O(N \log N)$。

## 代码

```cpp
#include <bits/stdc++.h>

#ifdef LOCAL_DEBUG
    #define dbg(x) (cout << #x <<  " = " << x << endl)
#else
    #define dbg(x)
#endif

using namespace std;

typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;
typedef pair<LL, LL> PLL;

struct Fenwick {
    vector<LL> tr;
    int n;

    void init(int sz) {
        tr.assign(sz + 10, 0);
        n = sz;
    }

    int lowbit(int x) {
        return x & -x;
    }

    void update(int pos, LL val) {
        while (pos <= n) {
            tr[pos] += val;
            pos += lowbit(pos);
        }
    }

    LL query(LL pos) {
        LL res = 0;
        while (pos) {
            res += tr[pos];
            pos -= lowbit(pos);
        }
        return res;
    }
};

LL calc(vector<LL> &a, LL n, LL k) {
    if (k < 0) {
        return 0;
    }

    Fenwick fen;
    fen.init(n);
    int l = 0;
    LL cur_inv_cnt = 0;
    LL res = 0;
    for (int r = 1; r <= n; r++) {
        LL val = a[r];
        LL less_or_equal_cnt = fen.query(val);
        LL bigger_cnt = r - l - 1 - less_or_equal_cnt;
        cur_inv_cnt += bigger_cnt;
        fen.update(a[r], 1);
        while (l < r && cur_inv_cnt > k) {
            LL contrib = fen.query(a[l + 1] - 1);
            cur_inv_cnt -= contrib;
            fen.update(a[l + 1], -1);
            l++;
        }
        res += r - l;
    }
    return res;
}

void solve() {
    LL n, k;
    cin >> n >> k;
    vector<LL> a(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }

    cout << calc(a, n, k) - calc(a, n, k - 1) << "\n";
}

int main() {
    #ifdef LOCAL_TEST
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
    #endif

    ios::sync_with_stdio(false);
    cin.tie(0);
    
    int T = 1;
    // cin >> T;
    while (T--) {
        solve();
    }
    
    return 0;
}
```

---

### 题解 22：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：mo_mo_yu0_0（UID 1359141）
- 发布时间：2026-04-07 19:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uiigo0l9

简单于 E。

看到恰好考虑差分容斥，题目转化为至多 $k$ 个逆序对。

显然，枚举右端点，树状数组维护逆序对个数，双指针模板题。

```c++
#include<bits/stdc++.h>
#define int long long
#pragma GCC optimize("Ofast")
#define fastIO ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
using namespace std;

const int maxn=5e5+10;
int n,a[maxn],k;
namespace BIT{
	int c[maxn];
	int lowbit(int x){
		return x&-x;
	}
	void change(int pos,int val){
		while(pos<=n)c[pos]+=val,pos+=lowbit(pos);
	}
	int query(int x){
		int ret=0;
		while(x)ret+=c[x],x-=lowbit(x);
		return ret;
	}
}using namespace BIT;
int sol(int k){
	memset(c,0,sizeof c);
	int tot=1;
	int ans=0;
	int sum=0;
	for(int i=1;i<=n;i++){
		sum+=query(n)-query(a[i]);
		change(a[i],1);
		while(sum>k&&tot<=i)change(a[tot],-1),sum-=query(a[tot]),++tot;
		ans+=i-tot+1;
	}
	return ans;
}
void solve(){
	cin>>n>>k;
	for(int i=1;i<=n;i++)cin>>a[i];
	cout<<sol(k)-sol(k-1);
}
signed main(){
	fastIO;
	int T=1;
//	cin>>T;
	while(T--)solve();
}

```

---

### 题解 23：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-04-07 14:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1na1zp8p

## 题意简述

给定一个 $1 \sim n$ 的排列 $\{p_n\}$，求有多少个子串满足逆序对正好有 $k$ 个。

## 思路

不难注意到逆序对数量的单调性：$[l,r]$ 的逆序对数量一定小于 $[l-1,r]$ 和 $[l,r+1]$ 的逆序对数量。

我们考虑使用双指针维护区间逆序对数量，这样问题就转化为如何快速实现区间移动。

- 添加最右端的数：在它的左边比它大的数都和它产生一对逆序对，答案增加这一部分。而当前区间内全部都在这个数的左边，只需要统计当前**大于这个数的数的数量**。

- 删除最左端的数：在它的右边比它小的数都和它产生一对逆序对，答案减少这一部分。同理也只需要统计当前**小于这个数的数的数量**。

而这些可以使用树状数组实现 $O(\log n)$ 维护。

## 再进一步

这时候直接使用尺取法开码就会发现伪了，有一个反例是 $\{1,3,2,4\}$，$k=1$。

尺取法在搜索到 $[2,4]$ 后并不会回退到 $[2,3]$，导致算出的答案少 $1$。

于是我们换个思路：考虑逆序对数量**不超过** $k$ 的子区间数。这个方法用双指针不难做。最后减去逆序对数量不超过 $k-1$ 的子区间数即可。

时间复杂度 $O(n \log n)$，空间复杂度 $O(n)$。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll = long long;
int n;
struct Fenwick
{
    ll val[500007];
    void clear()
    {
    	memset(val,0,sizeof(val));
  	}
    #define lowbit(x) ((x)&-(x))
    ll query(int x)//[1,x]和
    {
        ll ans = 0;
        while(x>0)
        {
            ans += val[x];
            x -= lowbit(x);
        }
        return ans;
    }
    void update(int x,ll d)
    {
        while(x<=n)
        {
            val[x] += d;
            x += lowbit(x);
        }
    }
    #undef lowbit
    inline ll query_range(int l,int r)//[l,r]和
    {
    	return query(r) - query(l-1);
    }
}t;
int p[500007]; 
inline ll getans(ll k)//逆序对数量不超过k的子区间数
{
	ll cur = 0;
	ll ans = 0;
	t.clear();
	for(int l=1,r=0;l<=n;l++)
	{
		while(r<n&&cur+t.query_range(p[r+1]+1,n)<=k)//尝试拓展右区间
		{
			r++;
			t.update(p[r],1); 
			cur += t.query_range(p[r]+1,n);
		}
		ans += r - l + 1;
		t.update(p[l],-1);//删除
		cur -= t.query(p[l]-1);
	}
	return ans;
}
ll k;
signed main()
{
	cin.tie(nullptr);
	cout.tie(nullptr);
	ios::sync_with_stdio(false); 
	cin>>n>>k;
	for(int i=1;i<=n;i++)
		cin>>p[i];
	if(k==0)//特判，不然会WA
		cout<<getans(0)<<'\n';
	else cout<<getans(k)-getans(k-1)<<'\n';
}
```

## 一些细节
- 开 `long long`。
- 特判 $k = 0$。

---

### 题解 24：ABC452F

- 作者：wzhm54nr（UID 1071328）
- 发布时间：2026-04-04 22:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y5yst05g

# 思路
一个不同于官解的思路，比官解好想好写好调得多。~~我才不会告诉你我没开 `long long` 导致赛时没过。~~

首先，左端点固定的时候，随着右端点的增大，逆序对的数量是单调不降的。于是考虑双指针，对于每个左端点维护第一个和最后一个合法位置。左端点移动的时候，记得扣除原左端点的贡献（这里有个边界，赛时卡了我一发，具体看代码）。实现的时候开两棵树状数组就好了。
# 代码
非常好写。改自赛时代码，但唯一的修改是开 `long long`。
```cpp
#include<bits/stdc++.h>
#define lb(x) (x&-x)
using namespace std;
const int N=5e5+5;
int n,a[N];
long long ans,tl,tr,k;
struct BIT{
int t[N];
void upd(int k,int x){
	for(;k;k-=lb(k))  t[k]+=x;
}
int ask(int k){
	int ans=0;
	for(;k<=n;k+=lb(k))  ans+=t[k];
	return ans;
}
}t1,t2;
signed main(){
	scanf("%d%lld",&n,&k);
	for(int i=1;i<=n;i++)  scanf("%d",a+i);
	for(int i=1,l=1,r=1;i<=n;i++){
		if(i>1){
			if(l==i-1)  l=i;
			else  t1.upd(a[i-1],-1),tl-=l-i-t1.ask(a[i-1]);
			if(r==i-1)  r=i;
			else  t2.upd(a[i-1],-1),tr-=r-i-t2.ask(a[i-1]);
		}
		for(;l<=n&&tl+t1.ask(a[l])<k;l++)  tl+=t1.ask(a[l]),t1.upd(a[l],1);
		for(;r<=n&&tr+t2.ask(a[r])<=k;r++)  tr+=t2.ask(a[r]),t2.upd(a[r],1);
		if(l<=n&&tl+t1.ask(a[l])==k)  ans+=r-l;
	}
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 25：题解：AT_abc452_f [ABC452F] Interval Inversion Count

- 作者：eXquisite_crYstalZ（UID 551673）
- 发布时间：2026-04-06 12:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uaerrrak

合法的区间想变成另一个合法区间，右端点右移的时候，左端点不可能左移，这启示我们可以思考双指针。

然而这个要求逆序对恰好等于 $K$ 的条件对于一个左端点对应的右端点其实是一段区间，所以如果直接这么做需要写一个神秘的“三指针”算法。

我们发现恰好等于 $K$ 的答案可以拆成小于等于 $K$ 的区间数量答案减去小于 $K$ 的区间数量答案。这样双指针的右端点只需要维护对于当前左端点能达到的最右位置即可。事实上和刚才“三指针”本质上是一样的，但是这个更好写一点。

移动指针对逆序对数量的影响可以使用树状数组维护。

```cpp
#include <cstdio>
#include <iostream>
#include <cstring>
#include <algorithm>

using namespace std;

typedef long long LL;

const int N = 500010;

int n; LL k;
int p[N];

struct Fenwick{
    int tr[N];
    void clr(){ memset(tr, 0, sizeof(tr)); }
    inline int lowbit(int x){ return x & -x; }
    void modify(int x, int v){
        for(int i = x; i <= n; i += lowbit(i))
            tr[i] += v;
    }
    int query(int x){
        int res = 0;
        for(int i = x; i; i -= lowbit(i))
            res += tr[i];
        return res;
    }
}bit;

LL solve(LL k){
    if(k < 0) return 0;
    bit.clr();
    LL ans = 0, cnt = 0;
    int l, r = 0;
    for(l = 1; l <= n; l++){
        while(r < n){
            int x = p[r + 1];
            LL add = r - l + 1 - bit.query(x);
            if(cnt + add > k) break;
            cnt += add; r++;
            bit.modify(x, 1);
        }
        ans += r - l + 1;
        bit.modify(p[l], -1);
        cnt -= bit.query(p[l] - 1);
    }
    return ans;
}

int main(){
    scanf("%d%lld", &n, &k);
    for(int i = 1; i <= n; i++)
        scanf("%d", &p[i]);
    printf("%lld\n", solve(k) - solve(k - 1));
    return 0;
}

```

---

