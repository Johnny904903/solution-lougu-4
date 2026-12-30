# AT_abc441_e [ABC441E] A > B substring

- 难度：提高+/省选−（difficulty=4）
- 标签：树状数组, 前缀和, 差分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc441_e

## 题目描述

给定一个由 `A`、`B`、`C` 三种字符组成的长度为 $ N $ 的字符串 $ S $。

$ S $ 的非空连续子串共有 $ \dfrac{N(N+1)}2 $ 个，请问其中包含的 `A` 数量多于 `B` 数量的子串有多少个？

请注意，即使两个子串内容相同，只要它们在 $ S $ 中取出的位置不同，就视为不同的子串。

子串 是指从 $ S $ 的开头删除 $ 0 $ 个或更多字符，以及从末尾删除 $ 0 $ 个或更多字符所得到的字符串。
例如，`AB` 是 `ABC` 的子串，但 `AC` 不是 `ABC` 的子串。

## 输入格式

输入通过标准输入给出，格式如下：

> $ N $ $ S $

## 输出格式

输出 $ S $ 的连续子串中，A 的数量多于 B 的数量的子串个数。

## 样例

### 样例输入 #1

```text
10
ACBBCABCAB
```

### 样例输出 #1

```text
8
```

### 样例输入 #2

```text
4
CCBC
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
36
CABACBBBBBAABABACCBCABCCABAABABBCBAC
```

### 样例输出 #3

```text
136
```

## 提示

### 样例解释 1
满足条件的子串共有 $ 8 $ 个：

`A`： $ S $ 的第 $ 1 $ 个字符到第 $ 1 $ 个字符

`AC`： $ S $ 的第 $ 1 $ 个字符到第 $ 2 $ 个字符

`CA`： $ S $ 的第 $ 5 $ 个字符到第 $ 6 $ 个字符

`CABCA`： $ S $ 的第 $ 5 $ 个字符到第 $ 9 $ 个字符

`A`： $ S $ 的第 $ 6 $ 个字符到第 $ 6 $ 个字符

`ABCA`： $ S $ 的第 $ 6 $ 个字符到第 $ 9 $ 个字符

`CA`： $ S $ 的第 $ 8 $ 个字符到第 $ 9 $ 个字符

`A`： $ S $ 的第 $ 9 $ 个字符到第 $ 9 $ 个字符

除了以上这些，没有其他子串满足条件，因此输出 $8$。

请注意，像 `A` 或 `CA` 可以从多个位置取出，但只要取出的位置不同，就视为不同的子串并分别计数。

### 样例解释 2
也有可能不存在满足条件的子串。

### 数据范围
- $ 1\le N\le5\times10 ^ 5 $。

- $ S $ 是一个由 `A`、`B`、`C` 组成的长度为 $ N $ 的字符串。

- $ N $ 是整数。

## 题解（共 19 篇，已抓取 19 篇）

### 题解 1：题解：AT_abc441_e AT_abc441_e [ABC441E] A > B substring

- 作者：月落彼岸的鲸（UID 1162593）
- 发布时间：2026-01-19 14:22
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/66alrq8a

### 题解：AT_abc441_e AT_abc441_e [ABC441E] A > B substring

[题目传送门 luogu](https://www.luogu.com.cn/problem/AT_abc441_e)

[题目传送门 AT](https://atcoder.jp/contests/abc441/tasks/abc441_e)

思路：

  首先看题，发现 $C$ 的位置对答案没影响,所以只考虑 $A$ 和 $B$。

  然后看，要子串中 $A$ 的数量大于 $B$，所以我们姑且将遍历 $A$ 时加 $1$，遍历到 $B$ 时减 $1$。每便利到一个就加上前面的小于他的，由此写出了暴力。
  ```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,ans,cnt,tr[2000005];//做了偏移，使原本减b时负的变成正的
string s;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0) ,cout.tie(0);
	cin>>n>>s;
	s=" "+s;
	tr[n]=1; 
	cnt=n;
	for(int i=1;i<=n;i++){
		cnt=cnt+(s[i]=='A')-(s[i]=='B');
	    tr[cnt]++;
	    for(int j=0;j<cnt;j++) ans+=tr[j];
	} 
	cout<<ans;


return 0;
}
```
发现要累加 $tr$ 这个数组，就想到用树状数组优化。
```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,ans,cnt,tr[2000005];
string s;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0) ,cout.tie(0);
	cin>>n>>s;
	s=" "+s;
	for(int i=n+1;i<2*n+1;i=i+(i&(-i))) tr[i]++;
	for(int i=1;i<=n;i++){
		cnt=cnt+(s[i]=='A')-(s[i]=='B');
		for(int i=cnt+n;i>0;i=i-(i&(-i))) ans+=tr[i];
		for(int i=cnt+n+1;i<2*n+1;i=i+(i&(-i))) tr[i]++;
	} 
	cout<<ans;


return 0;
}

```
时间复杂度是 $\Theta(n \ log \ n)$，再想一下优化。
看暴力代码，每次 $ans$ 加的是 $\sum_{i = 0}^{cnt} tr_i$，$cnt$ 每次变一个，所以我们只处理每次 $cnt$ 变化后的这个位置即可。
```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,ans,cnt,tr[2000005],o=0;//做了偏移，使原本减b时负的变成正的
string s;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0) ,cout.tie(0);
	cin>>n>>s;
	s=" "+s;
	tr[n]=1,cnt=n; 
	for(int i=1;i<=n;i++){
		if(s[i]=='A'){
			cnt++;
			o+=tr[cnt-1];
		} else if(s[i]=='B'){
			cnt--;
			o-=tr[cnt];
		}
	    tr[cnt]++;
	    ans+=o;
	} 
	cout<<ans;


return 0;
}
```
时间复杂度是 $\Theta(n)$，完美收工。

~~求过。~~

---

### 题解 2：AT_abc441_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-01-18 20:52
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/2rv2exzj

水 E 嘻嘻。

> 都 2026 年了，不会还有人在用树状数组求逆序对吧？
>
> 啊，那完了，好像还真有人用啊。

其实是顺序对喵。

---

考虑转化题意。

题目要求的是一段区间内的 `A` 数**严格大于** `B` 数，注意到区间，考虑前缀和。

设 $s_i$ 为前 $i$ 个字符的前缀和，其中，我们将 `A` 视作 $1$，将 `B` 视作 $-1$，将 `C` 视作 $0$ 并统计 $s$ 数组。

于是一段满足要求的区间 $[l,r]$ 就一定满足 $s_l < s_r$ 了。

这个时候就是板子顺序对了，树状数组可以轻松干掉它，当然归并也是可以的，只是比较麻烦。

哦对了因为会有负数和 $0$ 记得做遍离散化，或者整体偏移 $+n$ 好像也是可以的喵 qwq！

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
LL n,a[N],cnt,c[N],Ans;
string s;map<LL,LL> Ls;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
int Num(char h){
    if(h=='A')return 1;
    else if(h=='B')return -1;
    else return 0;
}
void upd(int x){while(x<=cnt)c[x]++,x+=x&-x;return;}
LL ask(int x){LL sum=0;while(x)sum+=c[x],x-=x&-x;return sum;}
int main(){
    n=read();cin>>s;s=" "+s;Ls[0]=0;
    for(int i=1;i<=n;i++)
        a[i]=a[i-1]+Num(s[i]),Ls[a[i]]=0;
    for(auto &u:Ls)u.se=(++cnt);
    for(int i=1;i<=n;i++)a[i]=Ls[a[i]];
    upd(Ls[0]);
    for(int i=1;i<=n;i++)
        Ans+=ask(a[i]-1),upd(a[i]);
    cout<<Ans<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 3：题解：AT_abc441_e [ABC441E] A > B substring

- 作者：Yore_Snow（UID 820097）
- 发布时间：2026-01-19 09:18
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/ve2uv4uk

题目大意：
你被给出一个长度为 $N$ 的字符串 $S$，其中包含三种字符：`A`、`B` 和 `C`。
$S$ 有 $\dfrac{N(N+1)} {2}$ 个非空连续子串。找出其中包含更多 `A` 的子串数量。
注意，如果两个子串在 $S$ 中的位置不同，即使它们作为字符串相等，也会被分别计数。

思路：
+ 两个数组 $a$ 和 $b$ 分别记录[前缀和](https://oi-wiki.org/basic/prefix-sum/)出现 `A`、`B` 的次数。  
  如果当前出现了 `A`：  
  $a_i = a_{i-1} + 1$  
  如果当前出现了 `B`：  
  $b_i = b_{i-1} + 1$
+ 一个数组 $d$ 存储区间段 `A` 比 `B` 多的个数，当然也可能是负数。  
  也就是 $d_i = a_i - b_i$。
+ 如果一个区间 $[l,r]$ 满足条件，那么一定有 $d_r > d_l$。

注意：记录前缀和的时候不能只有当前有 `A` 或 `B` 的时候记录。

这时候就可以直接写代码了 ~~（虽然会超时）~~：
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long LL;
const int N = 5e5+10;
int a[N]; // 记录A的前缀和
int b[N]; // 记录B的前缀和
int d[N];
int n;
int ans;
string s;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin >> n; // 输入
	cin >> s;
	s = " " + s; // 使下标从1开始
	for (int i = 1;i <= n;i++){
		b[i] = b[i-1];//记录前缀和
		a[i] = a[i-1];
		if (s[i] == 'A'){
			a[i] ++;
		}
		if (s[i] == 'B'){
			b[i] ++;
		}
	}
	for (int i = 1;i <= n;i++){
		d[i] = a[i] - b[i];
//		cout << d[i] <<" "; 
	}
	int j = 0;
	for (int i = 1;i <= n;i++){
		j= 0;
		while (j < i){
			if (d[j] < d[i]) ans ++; // 满足条件
			j++;
		}
	}
	cout << ans <<endl;
	return 0;
}
```

### 上面的代码会超时。

优化：使用[树状数组](https://oi-wiki.org/ds/fenwick/)，思路和上面一样。
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long LL;
const int N = 1000010;
int n;
string s;
LL a[N];
LL b[N];
LL d[N];
template<class T> // 树状数组
struct BIT{
	T c[N];
	LL size;
	void resize(LL s){
		size = s;
	}
	T query(LL x){
		T s = 0;
		assert(x <= size);
		while (x){
			s += c[x];
			x -= x & (-x);
		}
		return s;
	}
	void modify(LL x,T a){
		assert(x >= 0);
		while (x <= size){
			c[x] += a;
			x += x & (-x);
		}
	}
};
BIT<LL> c;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin >> n;
	cin >> s;
	s = " " + s;
	for (int i = 1;i <= n;i++){
		if (s[i] == 'A') a[i] = 1;
		if (s[i] == 'B') b[i] = 1;
	}
	for (int i = 1;i <= n;i++){
		a[i] += a[i-1];
		b[i] += b[i-1];
		d[i] = a[i] - b[i];
	}
	c.resize(2 * n + 1); // 向右偏移，保证不会负数
	c.modify(n+1,1);
	LL ans = 0;
	for (LL i = 1;i <= n;i++){
		ans += c.query(d[i]-1+n+1);
		c.modify(n+1+d[i],1);
	}
	cout << ans <<endl;
	return 0;
}

```

---

### 题解 4：题解：AT_abc441_e [ABC441E] A > B substring

- 作者：tuntunQwQ（UID 1360328）
- 发布时间：2026-01-18 12:09
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/5x6deifz

前置知识：树状数组。

比较典的套路，把 `A` 看成 $1$，`B` 看成 $-1$，`C` 看成 $0$。求有多少区间满足区间和大于 $0$，放到前缀和数组上就是对于每一个 $r$，在它之前有多少 $l$ 满足 $sum_r-sum_{l-1}>0$，即有多少 $l-1$ 满足 $sum_r>sum_{l-1}$。

枚举 $r$，我们要求的是：每次添加一个数，求比一个数小的数的个数。可以用权值树状数组：添加一个数 $x$，我们可以 `add(x,1)`；求比 $x$ 小的数的个数就是求 $x$ 的前缀和。

注意添加的数不一定为整数，我们可以将这些数都加上一个较大的值使它们都为正。$sum_0=0$，所以我们要先在 $0$ 的位置加一。

代码如下，可供参考：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+10,M=5e5+3;
int n,a[N],tr[N];long long ans;string s;
void add(int x,int y){
	while(x<=N-1){
		tr[x]+=y;
		x+=(x&(-x));
	}
}
int query(int x){
	int ret=0;
	while(x>0){
		ret+=tr[x];
		x-=(x&(-x));
	}
	return ret;
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>s;
	for(int i=0;i<n;i++){
		if(s[i]=='A')a[i]=1;
		else if(s[i]=='B')a[i]=-1;
	}
	for(int i=1;i<n;i++)a[i]+=a[i-1];
	add(0+M,1);
	for(int i=0;i<n;i++){
		ans+=query(a[i]+M-1);
		add(a[i]+M,1);
	}
	cout<<ans;
	return 0;
}
```

第一次正点打 abc，这次的 E 怎么这么水，~~疑似一月善待我~~。

---

### 题解 5：题解：AT_abc441_e AT_abc441_e [ABC441E] A > B substring

- 作者：He_XY（UID 1380676）
- 发布时间：2026-01-19 15:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r3ddrq8r

树状数组板子题。

注意到 $cnt_A >cnt_B$ 可以转化为 $cnt_{A} -cnt_{B} >0$，我们可以记录 $cnt_{A}-cnt_{B}$ 的前缀和，记为 $s$ 数组，从而在 $\mathcal{O}(1)$ 时间内得出一段连续区间内 $cnt_{A}-cnt_B$ 的值是否 $>0$。

对于一个固定的端点 $r$，要想使选择的区间合法，必须满足 $l \le r$ 且 $s_r -{s_{l -1}}>0$，因此，可以以值域为下标建立树状数组，维护每个 值对应的位置的个数，即可在 $\mathcal{O}(\log n)$ 时间内查询所有满足上述条件的 $l$ 的数量。

注意到 $s_i$ 的值域为 $[-N,N]$，而树状数组的下标必须 $\ge1$，所以将下标映射统一加上 $N + 1$ 即可。

[提交记录](https://atcoder.jp/contests/abc441/submissions/72534472)

:::success[AC 代码]

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 5e5 + 5;
int n;
int sum[N];
struct BIT{
    int c[N << 1];
    int lowbit(int x){return x & (-x);}
    void add(int k, int x){ while (k <= 2 * n + 1) c[k] += x, k += lowbit(k);}
    int query(int k){int res = 0; while (k >= 1) res += c[k], k -= lowbit(k); return res;}
}tr;
main(){
    string s; 
    cin >> n >> s;
    s = " " + s;
    for (int i = 1; i <= n; i++){
        if (s[i] == 'A') sum[i] = 1;
        else if (s[i] == 'B') sum[i] = -1;
    }
    tr.add(n + 1, 1);
    int ans = 0;
    for (int i = 1; i <= n; i++){
        sum[i] += sum[i - 1];
        ans += tr.query(sum[i] + n);
        tr.add(sum[i] + n + 1, 1);
    }
    cout << ans << endl;
}
```

:::

---

### 题解 6：题解：AT_abc441_e AT_abc441_e [ABC441E] A > B substring

- 作者：wanghuwang666（UID 1179108）
- 发布时间：2026-01-19 14:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mwyy7bjq

首先每个人都应该能想到 $O(n^2)$ 暴力写法。

预处理出 `A` 的前缀和 $sumA[i]$，`B` 的前缀和 $sumB[i]$，枚举 $l,r$ 检查是否满足 $sumA[r]-sumA[l-1]>sumB[r]-sumB[l-1]$。

然后利用推式子，$sumA[r]-sumA[l-1]>sumB[r]-sumB[l-1]$ 可得出 $sumA[r]-sumB[r]>sumA[l-1]-sumB[l-1]$。

于是我们枚举右端点 $r$ 检查有多少个左端点 $l$ 满足 $sumA[r]-sumB[r]>sumA[l-1]-sumB[l-1]$，加到答案里。

具体怎么实现，可以使用树状数组，每次更新完答案把 $sumA[i]-sumB[i]$ 加进树状数组里。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define unsigned long long

using namespace std;

char s[500005];
ll a[500005];
ll b[500005];
ll c[1000005];
int n;
int lb(int x){return x&(-x);}
void add(int x,ll v){
	for(;x<=1000001;x+=lb(x))c[x]+=v;
}
ll ask(int x){
	ll ans=0;
	for(;x;x-=lb(x))ans+=c[x];
	return ans;
}
int main(){
	scanf("%d",&n);
	scanf("%s",s+1);
	a[0]=b[0]=0;
	for(int i=1;i<=n;i++){
		a[i]=a[i-1];
		b[i]=b[i-1];
		if(s[i]=='A')a[i]++;
		if(s[i]=='B')b[i]++;
	}
	ll ans=0;
	add(a[0]-b[0]+n+1,1);//担心产生负数或零，加上n+1
	for(int i=1;i<=n;i++){
		ans+=ask(a[i]-b[i]+n+1-1);
		add(a[i]-b[i]+n+1,1);
	}
	printf("%lld",ans);
	return 0;
}
```

---

### 题解 7：题解：AT_abc441_e AT_abc441_e [ABC441E] A > B substring

- 作者：angsaide（UID 1837536）
- 发布时间：2026-01-19 14:51
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/y714o2nj

# [E 题](https://atcoder.jp/contests/abc441/tasks/abc441_e)题解

题面：给定一个只包含字符 $A,B,C$ 的字符串，统计 $A$ 的数量大于 $B$ 的数量的字串数量。

思路：不妨将 $A$ 设为 $1$，$B$ 设为 $-1$，$C$ 为 $0$，那么如果 $[l,r]$ 的区间和大于0，则这个区间 $A$ 的数量大于 $B$ 的数量。 但是由于 $N \le 5 \times 10^5$，于是乎，暴力代码过不了。接下来就思考怎样快速求出这个区间数量，设 $sum_i$ 为 $[1,i]$ 的区间和，不难发现如果 $[l,r]$ 的区间和大于 $0$，则 $sum_r-sum_{l-1} >0$，即 $l-1 <r $ 且 $sum_{l-1} < sum_r$ 这不就是将逆序对的定义反过来，暂且称它为**正序对**，这道题也就成了一道就正序对的板子题，非常简单。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int MAX=500010;
ll a[MAX],tmp[MAX],pre[MAX],ans;
void merge(ll l,ll mid,ll r)
{
    ll i=l,j=mid+1,k=l;
    while(i<=mid&&j<=r)
    {
        if(a[i]<a[j]){
			ans+=r-j+1;
			tmp[k++]=a[i++];
		}
        else tmp[k++]=a[j++];
    }
    while(i<=mid)
	{
		tmp[k++]=a[i++];
	}
    while(j<=r)
	{
		tmp[k++]=a[j++];
	}
    for(int i=l;i<=r;i++)
	{
		a[i]=tmp[i];
	}
}

void msort(ll l,ll r)
{
    if(l>=r)return;
    ll mid=(l+r)/2;
    msort(l,mid);
    msort(mid+1,r);
    merge(l,mid,r);
}
char c;
int main()
{
    int n;
    cin>>n;
    for(int i=1;i<=n;i++)
    {
        cin>>c;
        if(c=='A')pre[i]=pre[i-1]+1;
        else if(c=='B')pre[i]=pre[i-1]-1;
        else pre[i]=pre[i-1];
    }
    for(int i=1;i<=n;i++)
	{
		a[i]=pre[i];
	}
    ans=0;
    msort(0,n);
    cout<<ans;
    return 0;
}
```

---

### 题解 8：题解：AT_abc441_e [ABC441E] A > B substring

- 作者：Risen_Wind（UID 427045）
- 发布时间：2026-01-19 10:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/luzhcvhj

数据结构水题。

假设 $suma_i$ 表示从 $1$ 到 $i$ 中 `A` 字符的数量，$sumb_i$ 表示从 $1$ 到 $i$ 中 `B` 字符的数量。

我们先枚举一个起点 $i$，枚举一个终点 $j$，因此我们要满足的条件其实就是 $suma_j-suma_{i-1}\gt sumb_j-sumb_{i-1}$，把不等式变一下就是 $suma_j-sumb_j\gt suma_{i-1}-sumb_{i-1}$。

因此我们设 $c_i=suma_i-sumb_i$，所以这个问题实际上我们就是枚举一个 $i$，然后找一下 $i$ 后面有多少个 $j$ 满足 $c_j\gt c_{i-1}$，这个倒序枚举一下用 DS 直接秒了。

[提交记录。](https://atcoder.jp/contests/abc441/submissions/72565604)

---

### 题解 9：题解：AT_abc441_e [ABC441E] A > B substring

- 作者：LJQ0808（UID 1284873）
- 发布时间：2026-01-19 08:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4o7nrwy5

[传送门](https://www.luogu.com.cn/problem/AT_abc441_e)

# 题解
我们不直接数每个子串，而是定义一个“前缀差值”：

从左到右扫，维护一个 $res$ 变量，表示从开头到当前位置中 $A$ 比 $B$ 多多少。

记录 $dp_{n+x}$ 表示前缀差值等于 $x$ 的出现次数（加 $n$ 是为了防止下标为负）

用 $cnt$ 来表示到目前为止，有多少个历史前缀差值小于当前 $res$ 的值。

最后求终点为 $i$ 的所有 $cnt$ 之和即可。

AC code:
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const int N=1e6+5;
int n;
ll dp[N];
signed main(){
	//HAPPY!
	ios_base::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;
	ll ans=0,res=0,cnt=0;
	dp[n]=1;
	for(int i=1;i<=n;i++){
		char ch;
		cin>>ch;
		if(ch=='A'){
			cnt+=dp[n+res];
			res++;
		}
		if(ch=='B'){
			res--;
			cnt-=dp[n+res];
		}
		dp[n+res]++;
		ans+=cnt;
	}
	cout<<ans<<"\n";
	return 0;
}
```

---

### 题解 10：题解：AT_abc441_e [ABC441E] A > B substring

- 作者：NaPF6（UID 906854）
- 发布时间：2026-01-19 14:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/esbp5d2r

我们将 `A` 换成 $1$，将 `B` 换成 $-1$，将 `C` 换成 $0$。这样，问题就转换为求满足区间和大于 $0$ 的连续区间的个数。

先计算出数组的前缀和数组 $S$。考虑枚举区间的右端点 $r$，用树状数组维护出满足 $S_l\le S_r$ 的左端点 $l$ 的个数，将答案累加起来即可。

区间和有可能为负数，所以我们需要加上一个偏移量 $n+1$。

:::info[Code]
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N=5e5+5,M=1e6+5;
int n,a[N],sum;string s;ll ans;
namespace BIT{
	ll tr[M];
	int lowbit(int x){return x&(-x);}
	void update(int p,ll v){for(;p<=2*n+1;p+=lowbit(p))tr[p]+=v;}
	ll query(int p){ll res=0;for(;p;p-=lowbit(p))res+=tr[p];return res;}
}using namespace BIT;
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>s;
	for(int i=0;i<n;i++){
		if(s[i]=='A')a[i+1]=1;
		else if(s[i]=='B')a[i+1]=-1;
		else a[i+1]=0;
	}
    //开始的时候加个 0 进去，这样才能统计到左端点为 1 的区间
	update(n+1,1);
	for(int i=1;i<=n;i++){
		sum+=a[i];
		update(sum+n+1,1);
		ans+=query(sum+n);
	}
	cout<<ans;
	return 0;
}
```
:::

---

### 题解 11：题解：AT_abc441_e [ABC441E] A > B substring

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2026-01-19 10:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nrjh37ca

？

法一：区间和拆成前缀和相减，问题变成了逆序对问题。

法二：维护数据结构，遍历到 $i$ 时数据结构 $j$ 表示 $i$ 结尾的子段和等于 $j$ 的方案数。具体操作为单点修改，整体偏移，前缀查询，树状数组维护。

---

### 题解 12：题解：AT_abc441_e AT_abc441_e [ABC441E] A > B substring

- 作者：xuyinxuan2014（UID 1334453）
- 发布时间：2026-01-19 14:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wkbepn6k

[题目传送门](https://www.luogu.com.cn/problem/AT_abc441_e)

### 题意：

题目要你求在 $$\frac{n (n+1)}{2}$$ 个子串中求出有多少个子串中 $$A$$ 的个数严格大于 $$B$$。

### 思路：

我们假设每个字符都有权值，$$A$$ 为 $$1$$，$$B$$ 为 $$-1$$，$$C$$ 为 $$0$$。用一个变量 $$sum$$ 表示当前的总权值和，我们只要找出前面有几个权值和小于 $$sum$$ 即可，这个很明显可以用树状数组来做。

但是我们发现这个 $$sum$$ 有时候会为负数，树状数组不能存负数，所以需要偏移。而当全是 $$B$$ 的时候，$$sum$$ 会最小，值为 $$-n$$，所以偏移的值最少为 $$n$$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define lowbit(x) ((x)&-(x))
const int NR=1e6+5,MR=5e5+1;
string s;
int n,sum,tr[NR];
long long ans;
inline void update(int x,int w){
    while(x<=n+MR){
        tr[x]+=w;
        x+=lowbit(x);
    }
}
inline int query(int x){
    long long res=0;
    while(x){
        res+=tr[x];
        x-=lowbit(x);
    }
    return res;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
    cin>>n>>s;
	s=" "+s; 
	update(MR,1);
    for(int i=1;i<=n;i++){
        if(s[i]=='A') sum++;
        else if(s[i]=='B') sum--;
        ans+=query(sum-1+MR);
        update(sum+MR,1);
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 13：题解：AT_abc441_e [ABC441E] A > B substring

- 作者：MonKeySort_ZYczc（UID 1524111）
- 发布时间：2026-01-19 13:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lize9zuo

[P14846](https://www.luogu.com.cn/problem/P14846)，本题加强版，而且有意思得多。  
## 思路流程
很明显可以转化前缀和。设 $q_{1,i},q_{2,i}$ 分别是 $[1,i]$ 中 ```A,B``` 的数量，那么总区间数应该是  
$$
\sum _i^n\sum_j^i[q_{1,i}-q_{1,j-1}>q_{2,i}-q_{2,j-1}]
$$
。  
观察一下，$[q_{1,i}-q_{1,j-1}>q_{2,i}-q_{2,j-1}]$ 可以转化为 $[q_{1,i}-q_{2,i}>q_{1,j-1}-q_{2,j-1}]$，那么树状数组统计一下就行。  
当然可以把 $q_{1,i}-q_{2,i}$ 离散化，但注意到这个值 $\in[-N,N]$，于是直接加上 $N+1$ 作为树状数组中的下标（避免经典的零下标在树状数组中的死循环）即可。  
时间复杂度 $O(n\log n)$。    

文章开头的加强版也和此题类似。可以去写写。
## 代码实现
[Link](https://atcoder.jp/contests/abc441/submissions/72506340)。

---

### 题解 14：题解：AT_abc441_e [ABC441E] A > B substring

- 作者：reinvnt（UID 1420984）
- 发布时间：2026-01-19 11:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wg8oggzb

## 前言
蒟蒻树状数组写的烂，约等于不会，所以写的线段树。
## Solution
我们令 $num_{l,r}$ 表示区间 $[l,r]$ 中 $A$ 的数量减 $B$ 的数量。

我们考虑开一个权值线段树，维护 $num_{l,r}$ 的出现次数。

显而易见的，这个信息是有可减性的，所以如果要快速求出 $[l,r]$ 是否满足 $num_{l,r} > 0$，我们可以用 $num_{1,r}-num_{1,l-1}$ 得到 $num_{l,r}$。

我们令 $sum$ 表示答案。

在确定右端点 $now_r$ 的情况下，我们要求出 $\left|\{now_l \in [1,now_r] \mid (num_{1,now_r}-num_{1,now_l-1}>0)\}\right|$，转换一下，将式子转为 $\left|\{now_l \in [1,now_r] \mid (num_{1,now_l-1}<num_{1,now_r})\}\right|$，将这个值加到 $sum$ 中，最后输出 $sum$ 即可。

我们发现有些 $num_{1,i}$ 是小于等于 $0$ 的，我赛时的做法是开两颗线段树，一颗维护正值，一颗维护负值，再用一个变量存有多少个 $i$ 满足 $num_{1,i}=0$，每次计算时稍微加点判断即可。
## Code
```cpp
#include<bits/stdc++.h>

#define ztyroy_AK_ABC_441
#define hyc_qcz_jmr_baoyouwo_AC

#define made_by_ztyroy return 0;
#define int long long

#define rep(i,f,s) for(int i=f;i<=s;i++)
#define fep(i,f,s) for(int i=f;i<s;i++)
#define per(i,f,s) for(int i=f;i>=s;i--)
#define pef(i,f,s) for(int i=f;i>s;i--)

namespace FastIO{
	template <typename T> inline void read(T &x){
		x=0;
		T f=1;
		T c=getchar();
		for(;!isdigit(c);c=getchar()){
			if(c=='-'){
				f=-1;
			}
		}
		for(;isdigit(c);c=getchar()){
			x=(x<<1)+(x<<3)+(c^48);
		}
		x*=f;
	}
	template <typename T> void print(T x){
		if(x<0){
			x=-x;
			putchar('-');
		}
		if(x>9){
			print(x/10);
		}
		putchar((x%10)^48);
	}
}

using namespace std;
using namespace FastIO;
struct Segment_Tree{
	int l;
	int r;
	int sum;
}z[2000005],f[2000005];
int n,zero_num=1,a_num,b_num,ans;
string s;
void build(int l,int r,int now){
	z[now].l=l;
	z[now].r=r;
	f[now].l=l;
	f[now].r=r;
	if(l==r){
		return ;
	}
	build(l,((l+r)>>1),now*2);
	build(((l+r)>>1)+1,r,now*2+1);
}
void update_z(int l,int now){
	if(z[now].l==z[now].r){
		z[now].sum++;
		return ;
	}
	if(((z[now].l+z[now].r)>>1)>=l){
		update_z(l,now*2);
	}
	if(((z[now].l+z[now].r)>>1)<l){
		update_z(l,now*2+1);
	}
	z[now].sum=z[now*2].sum+z[now*2+1].sum;
}
void update_f(int l,int now){
	if(f[now].l==f[now].r){
		f[now].sum++;
		return ;
	}
	if(((f[now].l+f[now].r)>>1)>=l){
		update_f(l,now*2);
	}
	if(((f[now].l+f[now].r)>>1)<l){
		update_f(l,now*2+1);
	}
	f[now].sum=f[now*2].sum+f[now*2+1].sum;
}
int get_ans_z(int l,int r,int now){
	if(l<=z[now].l&&z[now].r<=r){
		return z[now].sum;
	}
	int res=0;
	if(((z[now].l+z[now].r)>>1)>=l){
		res+=get_ans_z(l,r,now*2);
	}
	if(((z[now].l+z[now].r)>>1)<r){
		res+=get_ans_z(l,r,now*2+1);
	}
	return res;
}
int get_ans_f(int l,int r,int now){
	if(l<=f[now].l&&f[now].r<=r){
		return f[now].sum;
	}
	int res=0;
	if(((f[now].l+f[now].r)>>1)>=l){
		res+=get_ans_f(l,r,now*2);
	}
	if(((f[now].l+f[now].r)>>1)<r){
		res+=get_ans_f(l,r,now*2+1);
	}
	return res;
}
signed main(){
	ztyroy_AK_ABC_441
	hyc_qcz_jmr_baoyouwo_AC
	read(n);
	cin>>s;
	s=' '+s;
	build(1,n,1);
	rep(i,1,n){
		if(s[i]=='A'){
			a_num++;
		}
		if(s[i]=='B'){
			b_num++;
		}
		if(a_num>b_num){
			ans+=get_ans_z(1,a_num-b_num-1,1)+zero_num+get_ans_f(1,n,1);
			update_z(a_num-b_num,1);
		}
		else if(a_num==b_num){
			ans+=get_ans_f(1,n,1);
			zero_num++;
		}
		else if(a_num<b_num){
			ans+=get_ans_f(b_num-a_num+1,n,1);
			update_f(b_num-a_num,1);
		}
	}
	print(ans);
	made_by_ztyroy
}
```

---

### 题解 15：题解：AT_abc441_e [ABC441E] A > B substring

- 作者：anke2017（UID 1076971）
- 发布时间：2026-01-19 11:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/u6fomv8u

好送啊这 E。

字符串题先看能不能转成序列。

首先 `C` 是一点用没有的，把它改成 $0$，`A` 我们改成 $1$，`B` 改成 $-1$。问题马上变成了在一个序列上求区间和 $>0$ 的区间数量。

经典前缀和之后发现一个区间 $[l,r]$ 满足条件的充要条件是 $sum_{r}<sum_{l-1}$，进行取反之后显然等价于求 $sum$ 数组的逆序对数。直接套板子即可。我用的是树状数组。

```cpp
#include<bits/stdc++.h>
using namespace std;
int sum[501010];int n;
struct tree{
	int t[1010101];
	void add(int p){
		while(p<=2*n+1)t[p]++,p+=(p&-p);//最大值域是 2*n+1
	}
	int query(int p){
		int ans=0;
		while(p)ans+=t[p],p=((p-1)&p);
		return ans;
	}
}fenwick;//好像可以套 atcoder 库模板，但是我不知道怎么用
int main(){
	cin>>n;
	string s;cin>>s;
	for(int i=0;i<n;i++){
		if(s[i]=='A')sum[i+1]=1;
		else if(s[i]=='B')sum[i+1]=-1;
		sum[i+1]+=sum[i];
	}
	for(int i=1;i<=n;i++)sum[i]+=n+1;//防止树状数组越界
	//sum[i]<sum[j]
	long long ans=0;
	fenwick.add(n+1);
	for(int i=1;i<=n;i++){
		ans+=fenwick.query(sum[i]-1);
		fenwick.add(sum[i]);
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 16：AT_abc441_e

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-01-18 20:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kse0v9f9

## 做法
比较典型的区间问题。

首先我们简化题面。
> 一个长度为 $N$ 的数列 $a_i$，由 $-1,0,1$ 组成。问 $\sum_{i=l}^{r} a_i>0$ 的区间 $[l,r]$ 数量。

然后对于一个区间之和，最直接的处理是用前缀和表示。当 $s_r>s_{l-1}$ 时认为该区间之和大于 $0$。

所以我们从左往右处理，动态的求出小于当前 $s_i$ 的位置数量。即以当前位置为右端点，这些小于当前 $s_i$ 的位置就可以为当前左端点形成合法区间。

所以我们维护值域，统计小于当前位置值的位置数量即可。

## 代码
::::success[赛时代码]
用的是线段树，但不影响。
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e6+10;
struct node{
	int l,r,sum;
}tree[4*N];
int a[N],n,m,ans,c[N],s[N];

void build_lintree(int root,int l,int r)
{
	tree[root].l=l,tree[root].r=r;
	if(l==r)
	{
		tree[root].sum=a[l];
		return ;
	}
	int mid=(l+r)/2;
	build_lintree(root*2,l,mid);
	build_lintree(root*2+1,mid+1,r);
	tree[root].sum=tree[root*2].sum+tree[root*2+1].sum;
//	cout<<l<<" "<<r<<" "<<tree[root].sum<<"\n";
}
void updata(int root,int x,int k)
{
	if(tree[root].l==tree[root].r )
	{
		tree[root].sum+=k;
		return ;
	}
	int mid=(tree[root].l+tree[root].r)/2;
	if(x<=mid)
	{
		updata(root*2,x,k);
	}
	else
	{
		updata(root*2+1,x,k);
	}
	tree[root].sum=tree[root*2].sum+tree[root*2+1].sum;
}

int query(int root,int l,int r)
{
	if(tree[root].l>=l && tree[root].r<=r)
	{
		return tree[root].sum;
	}
	int mid=(tree[root].l+tree[root].r)/2,ans=0;
	if(l<=mid)
	{
		ans+=query(root*2,l,r);
	}
	if(r>mid)
	{
		ans+=query(root*2+1,l,r);
	}
	return ans;
}
signed main() {
	ios::sync_with_stdio(0);
	cout.tie(0);
	cin.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++)
    {
        char cc;
        cin>>cc;
        if(cc=='A')c[i]=1;
        else if(cc=='B')c[i]=-1;
        else c[i]=0;
    }
    build_lintree(1,1,n*2+1);
    updata(1,n+1,1);
    for(int i=1;i<=n;i++)//+500000
    {
        s[i]=s[i-1]+c[i];
        updata(1,s[i]+n+1,1);
        ans+=query(1,0,s[i]+n);
        // cout<<s[i]<<" "<<ans<<"\n";
    }
    cout<<ans;
	return 0;
}
```
::::

---

### 题解 17：题解：AT_abc441_e [ABC441E] A > B substring

- 作者：Exscallop64_（UID 732034）
- 发布时间：2026-01-18 20:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ta1tbdps

## 思路

给定一个长度为 $n$ 的字符串 $s$，仅包含字符 `A`、`B`、`C`。求它有多少个子串满足该子串中 `A` 的数量大于 `B` 的数量。

## 思路

前缀和思想，首先令 $f_i = \sum\limits_{j=1}^{i} [s_j=$`A`$]$，$g_i = \sum\limits_{j=1}^{i} [s_j=$`B`$]$，那么对于子串 $s[l,r]$（$s_l s_{l+1}\dots s_{r-1}s_r$）它满足条件当且仅当：$f_r - f_{l-1} > g_r - g_{l-1}$，即 $f_r - g_r > f_{l-1}-g_{l-1}$。

令 $a_i = f_i - g_i$，则答案为 $\sum\limits_{i=1}^{n}\sum\limits_{j=0}^{i-1} [a_j < a_i]$。

这不显然类似于逆序对吗？但考虑 $a_i$ 的取值范围为 $[-n,n]$，故我们可以令 $a_i' = a_i + n + 1$，将其变为正数，再使用树状数组。

具体实现上，从 $1$ 扫到 $n$ 时，可以动态维护一个变量 $x$，遇到 `A` 则加一，遇到 `B` 则减一，最后扫到 $i$ 则 $a_i = x$。

时间复杂度 $O(n \log n)$，空间复杂度 $O(n)$。

```cpp
#include<bits/stdc++.h>

using namespace std;

using ll = long long;

const int MAXN = 5e5 + 5, MAXV = 1e6 + 5;

int n, tr[MAXV];
ll ans;
string s;

void Add(int x, int k){
  for(; x <= n + n + 5; tr[x] += k, x += x & -x);//保险起见上限设为 n + n + 5
}

int Query(int x){
  int res = 0;
  for(; x; res += tr[x], x -= x & -x);
  return res;
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n >> s;
  int sum = 0;
  Add(sum + n + 1, 1);//注意将 a[0] 加进去
  for(int i = 0; i < n; i++){
    if(s[i] == 'A') sum++;
    else if(s[i] == 'B') sum--;
    ans += Query(sum + n);//即 (sum + n + 1) - 1
    Add(sum + n + 1, 1);
  }
  cout << ans;
  return 0;
}
``````

---

### 题解 18：题解：【ABC441】E - A > B substring

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2026-01-06 20:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rjsai3n9

# 题解：【ABC441】E - A > B substring

题面：[【ABC441】E - A > B substring](https://atcoder.jp/contests/abc441/tasks/abc441_e)。

## 题目简述

给你一个长度为 $N$ 的字符串 $S$，它只包含三种字符：`A`、`B` 和 `C`。

在 $S$ 中共有 $\frac{N(N + 1)}{2}$ 个非空连续子串。请你计算其中有多少个子串里，`A` 的数量比 `B` 多。

注意，即使两个子串的内容相同，只要它们在 $S$ 中的位置不同，也要分别计数。

### 数据范围

- $1 \leq N \leq 5 \times 10^5$；

- $S$ 是一个长度为 $N$ 的字符串，只包含 `A`、`B` 和 `C`；

- $N$ 是一个整数。

## 知识点简述

### 树状数组

树状数组支持两种操作：**单点修改**和**区间查询**。

- **单点修改**：给定 $x, d$，将 `a[x]` 增加 $d$；

- **区间查询**：给定 $l, r$，求 `a[l...r]` 的和。

比较一下普通数组和树状数组的复杂度：

| 操作| 普通数组 | 树状数组 |
|:-:|:-:|:-:|
| **单点修改** | $O(1)$ | $O(\log n)$ |
| **区间查询** | $O(n)$ | $O(\log n)$ |

具体的原理可以参考 [OI-Wiki：树状数组](https://oi.wiki/ds/fenwick)。

## 主要思路

树状数组板子题。

用前缀和的思想预处理一个数组 $a$，对于每个 $a_i$，当前字符为 `A` 则 $+1$，当前字符为 `B` 则 $-1$。

那么问题就变成了求满足 $a_i < a_j$ 的数对 $(i, j)$ 的数量，用树状数组记录即可。

## 代码解析

### 树状数组

树状数组模版：

```cpp line-numbers
class tree {
private:
    int n;
    vector<int> a;
public:
    tree(int _n) : n(_n), a(_n + 1, 0) {}
    inline void set(int idx, int num) {
        for (idx; idx <= n; idx += (idx & -idx)) {
            a[idx] += num;
        }
        return;
    }
    inline int get(int idx) {
        int sum = 0;
        for (idx; idx > 0; idx -= (idx & -idx)) {
            sum += a[idx];
        }
        return sum;
    }
};
```

### 维护

处理 $a$ 数组并维护：

```cpp line-numbers
vector<int> a(n + 1, 0); // 预处理
for (int i = 0; i < n; i++) {
    a[i + 1] = (s[i] == 'A' ? a[i] + 1 : (s[i] == 'B' ? a[i] - 1 : a[i]));
}
tree tr(n * 2 + 5); // 树状数组初始化
ll ans = 0;
for (int i = 0; i <= n; i++) {
    int idx = a[i] + n + 1;
    ans += tr.get(idx - 1); // 累加答案
    tr.set(idx, 1);
}
```

## 时间复杂度

写完代码，分析时间复杂度。

### 预处理

- $a$ 数组：$O(N)$。

### 维护

- 树状数组：单次 $O(\log N)$，总计 $O(N \log N)$。

综上，代码的时间复杂度为 $O(N \log N)$，满足要求，可过。

## 完整代码

:::success[Code]
```cpp line-numbers
// Date: 2026-01-17
// Writer: Jason_wzc
#include <iostream>
#include <vector>
#include <algorithm>
#include <climits>
#include <atcoder/all>
#define endl '\n'
using namespace std;
typedef long long ll;

class tree {
private:
    int n;
    vector<int> a;
public:
    tree(int _n) : n(_n), a(_n + 1, 0) {}
    inline void set(int idx, int num) {
        for (idx; idx <= n; idx += (idx & -idx)) {
            a[idx] += num;
        }
        return;
    }
    inline int get(int idx) {
        int sum = 0;
        for (idx; idx > 0; idx -= (idx & -idx)) {
            sum += a[idx];
        }
        return sum;
    }
};

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    int n;
    string s;
    cin >> n >> s;
    vector<int> a(n + 1, 0);
    for (int i = 0; i < n; i++) {
        a[i + 1] = (s[i] == 'A' ? a[i] + 1 : (s[i] == 'B' ? a[i] - 1 : a[i]));
    }
    tree tr(n * 2 + 5);
    ll ans = 0;
    for (int i = 0; i <= n; i++) {
        int idx = a[i] + n + 1;
        ans += tr.get(idx - 1);
        tr.set(idx, 1);
    }
    cout << ans << endl;
    return 0;
}
```
:::

## 参考资料

本题解在以下**两个方面**参考了资料：

1. “知识点简述”部分，参考 [OI-Wiki：树状数组](https://oi.wiki/ds/fenwick)；

2. “题目简述”部分，参考 Vjudge 由 LLM（gpt-4.1-mini）翻译的[题面](https://vjudge.net/problem/AtCoder-abc441_e#author=GPT_zh)。

## 附录

感谢你看到了这里，不过能不能留下一个点赞、收藏、评论和关注呢？非常感谢。

---

### 题解 19：题解：AT_abc441_e [ABC441E] A > B substring

- 作者：SClan_Official（UID 911054）
- 发布时间：2026-01-19 13:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dy0lelv0

考虑定一求一，枚举左端点。

我们发现一个区间 $[l,r]$ 满足条件等价于 $\mathrm{cntA}_r - \mathrm{cntA}_{l-1} > \mathrm{cntB}_r - \mathrm{cntB}_{l-1}$（其中 $\mathrm{cntA}$ 和 $\mathrm{cntB}$ 分别表示前缀 $\texttt A$ 和 $\texttt B$ 的数量），也就是 $\mathrm{cntA}_r - \mathrm{cntB}_r>\mathrm{cntA}_{l-1}-\mathrm{cntB}_{l-1}$。那我们就用 $S_i$ 来表示 $\mathrm{cntA}_i - \mathrm{cntB}_i$。

注意到 $S_r-S_{l-1}>0$ 等价于 $S_r>S_{l-1}$ 也就是 $S_r\ge S_{l-1}+1
$，然而需要满足 $r\ge l$。那么在 $l$ 右移一位的时候删除掉原来的 $l$ 的 $S$ 值，然后累加答案即可。使用树状数组即可，树状数组处理后缀信息和前缀一样是 trivial 的。

我的代码里用的是反过来处理的方式，即左端点从右往左动。也是类似的。

:::info[代码&提交记录]

[submission](https://atcoder.jp/contests/abc441/submissions/72546608)。

```cpp
#include <cstdio>
#include <string>
#include <iostream>
#include <set>

using namespace std;

int amb[500005], xval[500005];

int xvv[1000010];

int qsum(int x)
{
	x = 500005 - x;
	int sum = 0;
	do
	{
		sum += xvv[x];
	} while (x -= x & -x);
	return sum;
}

void qadd(int x, int y)
{
	x = 500005 - x;
	do
	{
		xvv[x] += y;
	} while ((x += x & -x) <= 1000005);
}

int main()
{
	int n;
	scanf("%d", &n);
	string str;
	cin >> str;
	int cc = 0;
	set<int> st;
	for (int i = 0; i < n; i++)
	{
		xval[i] = (str[i] == 'A' ? 1 : (str[i] == 'B' ? -1 : 0));
		if (i == 0) amb[i] = xval[i];
		else amb[i] = amb[i - 1] + xval[i];
	}
	int ygg = 0;
	long long sum = 0;
	for (int i = n - 1; i >= 0; i--)
	{
		if (str[i] == 'A') ygg++;
		if (str[i] == 'B') ygg--;
		qadd(xval[i] - ygg, 1);
		sum += qsum(-ygg + 1);
	}
	printf("%lld\n", sum);
	return 0;
}
```
:::

---

