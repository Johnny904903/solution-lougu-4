# AT_agc005_c [AGC005C] Tree Restoring

- 难度：提高+/省选−（difficulty=5）
- 标签：树的直径, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc005_c

## 题目描述

青木君非常喜欢数列和树。

某天，青木君从高桥君那里得到了一个长度为 $N$ 的数列 $a_1,\ a_2,\ ...,\ a_N$。看到这个数列后，他萌生了构造一棵树的想法。

青木君想要构造的是一棵具有 $N$ 个顶点的树，且对于每个 $i\ =\ 1,2,...,N$，顶点 $i$ 到其最远顶点的距离恰好等于 $a_i$。其中，每条边的长度均为 $1$。

请判断是否存在满足条件的树。

## 输入格式

第一行一个整数 $N$，表示数列长度。

第二行 $N$ 个整数，第 $i$ 个整数表示 $a_i$。

## 输出格式

输出仅一行：如果存在满足条件的树，输出 `Possible`；否则，输出 `Impossible`。

## 样例

### 样例输入 #1

```text
5
3 2 2 3 3
```

### 样例输出 #1

```text
Possible
```

### 样例输入 #2

```text
3
1 1 2
```

### 样例输出 #2

```text
Impossible
```

### 样例输入 #3

```text
10
1 2 2 2 2 2 2 2 2 2
```

### 样例输出 #3

```text
Possible
```

### 样例输入 #4

```text
10
1 1 2 2 2 2 2 2 2 2
```

### 样例输出 #4

```text
Impossible
```

### 样例输入 #5

```text
6
1 1 1 1 1 5
```

### 样例输出 #5

```text
Impossible
```

### 样例输入 #6

```text
5
4 3 2 3 4
```

### 样例输出 #6

```text
Possible
```

## 提示

### 样例解释 1

![](https://atcoder.jp/img/agc005/cda0380bb5cd1b9502cfceaf2526d91e.png)

上图是满足条件的树的一个例子。红色箭头表示到最远顶点的路径。

### 数据范围

- $2 \le N \le 100$
- $1 \le a_i \le N-1$

## 题解（共 19 篇，已抓取 19 篇）

### 题解 1：AT2061 [AGC005C] Tree Restoring 萌新题解8th

- 作者：Hasinon（UID 208967）
- 发布时间：2022-02-19 14:32
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/p38kiwi5

有一个结论，对于任意一个点，离他最远的点一定是它直径两端点中的一个。  

虽然与此题没有啥关系，但是我们容易因此想到找直径。  

直径的两端点一定是 $a$ 值最大的。
- 当他们的 $a$ 值为偶数的时候，如 $a=2$。
![](https://cdn.luogu.com.cn/upload/image_hosting/hduzaxf0.png)

从两端到中间到两端的 $a$ 值从 $a$ 下降到 $a/2+1$ 再上升到 $a$。

- 当他们的 $a$ 值为奇数的时候，如 $a=3$。
![](https://cdn.luogu.com.cn/upload/image_hosting/q1nqvimb.png)

从两端到中间到两端的 $a$ 值从 $a$ 下降到 $a/2$ 再上升到 $a$。

所以我们开个桶，第 $i$ 位记录 $a$ 值为 $i$ 的有几个，然后减去构造直径所需的点。 

- 如果发现构造不出来直径。（减去之后为剩余点数为负）  

- 如果发现有比直径上最小值更小的点。（由最前面的结论知，其他点的 $a$ 值不可能小于直径上的最小值）

就无法构造出这棵树。

code:
```cpp
#include<bits/stdc++.h>
#define ll long long
#define pb push_back
#define FOR(i,a,b) for(int i=(a); i<=(b); ++i)
#define ROF(i,a,b) for(int i=(a); i>=(b); --i)
using namespace std;
const ll N=100;
ll a[N+10],vis[N+10];
ll mmax=0,n;
//
bool sol(){
	ll mid=mmax/2+1;
	FOR(i,mid,mmax){
		vis[i]-=2;
		if(vis[i]<0) return 0;
	}
	if(!(mmax&1)){
		--vis[mid-1];
		if(vis[mid-1]<0) return 0;
		--mid;
	}
	FOR(i,1,mid){
		if(vis[i]) return 0;
	}
	return 1;
}
int main() {
	n=gt(),mmax=0;
	FOR(i,1,n){
		a[i]=gt();
		++vis[a[i]];
		mmax=max(mmax,a[i]);
	} 
	sol()?printf("Possible\n"):printf("Impossible\n");
}


```

---

### 题解 2：AGC005C 题解

- 作者：MiRaciss（UID 225883）
- 发布时间：2021-04-16 20:23
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/fh3carue

很容易发现，可以把图拆成一条条链。那么所给的$a_i$中最大的即为图中最长的链的长度。


首先需要判断它能否构成一条链。如果一条链都不满足，那么肯定不成。

而一条链怎么判呢？

引入一个叫中间点的东西，即为$a_i$最小的点，可以发现它在链的中间，于是形象的称其为中间点，

如果$a_i$中的最小值无法达到$\lfloor \frac{x+1}{2} \rfloor$，那么就说明无法完成构图，因为一条链中的最小长度的点即为中间点，中间点到两端的长度就为$\lfloor \frac{x+1}{2} \rfloor$:

```cpp
if(Min<(Max+1)/2){
	printf("Impossible\n");		
	return 0;
}
```

接下来，我们对最长链的长度进行分类讨论。


如果长度是奇数，那么中间点就应该合成一个；如果长度为偶数，那么中间点就应该有两个。如果不满足，则直接结束

```cpp
if(Max&1){						//有奇数个点 
	if(f[Min]!=2){	
		printf("Impossible\n");	
		return 0;
	}
}
else {							//有偶数个点 
	if(f[Min]!=1){		
		printf("Impossible\n");
		return 0;
	}
}

```

我们可以发现，~~链是轴对称图形~~，链从中间点向左右两边，长度应该是对称的，所以从中间点的旁边的点开始算起,一定有另一个点的$a_i$值和其相等，所以除中间点外每个点都至少有两个，小于两个，就不成立。

```cpp
void Cheak(int Max){
	for(int i=(Max+1)/2+1;i<=Max;i++){	//从中间点的旁边的两个点开始算起 
		if(f[i]<2){		//对称，答案应该超过两个 
			printf("Impossible\n");
			return ;
		}
	}
	printf("Possible\n");
}

```

然后就完了qwq


```cpp
#include<bits/stdc++.h>
using namespace std;

int f[105];
int a[105];
int Max=0,Min=105;
int n;

void Cheak(int Max){
	for(int i=(Max+1)/2+1;i<=Max;i++){	//从中间点的旁边的两个点开始算起 
		if(f[i]<2){		//对称，答案应该超过两个 
			printf("Impossible\n");
			return ;
		}
	}
	printf("Possible\n");
}

int main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		scanf("%d",&a[i]);
		f[a[i]]++;
		Max=max(Max,a[i]);
		Min=min(Min,a[i]);
	}
	if(Min<(Max+1)/2){
		printf("Impossible\n");		//如果连一条链都不可以达到 
		return 0;
	}
	if(Max&1){						//有奇数个点 
		if(f[(Max+1)/2]!=2){		//两个中间点合成一个，那么Max应该为偶数 
			printf("Impossible\n");	
			return 0;
		}
		Cheak(Max);
	}
	else {							//有偶数个点 
		if(f[Max/2]!=1){			// 中间点没有合为一个，Max为奇数 
			printf("Impossible\n");
			return 0;
		}
		Cheak(Max);
	}
	return 0;
}
```

---

### 题解 3：题解 AT2061 【[AGC005C] Tree Restoring】

- 作者：installb（UID 31440）
- 发布时间：2020-02-26 18:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/esryut90

先分析条件，本题给出了对每一个点，在树中离它距离最远的点与它的距离 $a_i$。  

可以想到树的直径的性质：  
- 距离任意点最远的点一定是直径的一个端点。  

通过题目条件得知了直径的长度（$len=\max{a_i}+1$）考虑先将一条直径构造出来，树至少存在一条直径。如果不能够选出点构造出直径，则为 `Impossible`。  

删去构造直径用到的点后，剩下的点的必有 $a_i\leq len-1$，我们观察能否使这些点的要求满足，这里根据树直径的上述的性质，把该点与直径上某一点相连，达到的最大距离为 $len-1$，最小距离为与直径中点相连的 $\lfloor\frac{len}{2}\rfloor+1$。  

显然直接把点与直径上的点直接相连可以取到最大值与最小值之间的任何一个值，所以没必要把点挂在别的点上，把所有点都挂在直径上就可以了。  

如果有 $a_i$ 比最小值小的点就不合法。

给张图，结合理解，黑链是直径，数字代表距离，~~画的有点丑吧~~。  
![](https://cdn.luogu.com.cn/upload/image_hosting/7azt7pps.png)  

```cpp
#include <cstdio>
#include <iostream>
#include <algorithm>
#include <cstring>
#include <vector>
using namespace std;
typedef long long LL;
const LL INF = 0x3f3f3f3f3f3f3f3f;

LL n,a;
LL mx = 0,cnt[100005];

int main(){
	ios::sync_with_stdio(false);
	cin >> n;
	for(LL i = 1;i <= n;i ++){
		cin >> a; mx = max(mx,a);
		cnt[a] ++;
	}
	for(LL i = 0;i <= mx;i ++) cnt[max(i,mx - i)] --;
	for(LL i = 1;i <= n;i ++) if(cnt[i] < 0){ cout << "Impossible" << endl; return 0; }
    // 组不成这条直径，这里直接减，减成负数代表不够用了
	
	for(LL i = 0;i <= ((mx + 1) >> 1);i ++) if(cnt[i] > 0){ cout << "Impossible" << endl; return 0; }
    // 距离太小无法满足

	cout << "Possible" << endl;
	return 0;
}
```

原评分 $\sf{\color{blue}1954}$  
还是感觉没那么难  
考察知识：树的直径及其性质  
实现难度/代码难度：几乎没有  
思维难度：还行吧，主要是树的直径的相关技巧

---

### 题解 4：题解 AT2061 【Tree Restoring】

- 作者：CYJian（UID 20782）
- 发布时间：2019-12-19 08:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gxcmxq2k

## AGC005C

首先我们发现，最远的一对点的链拉出来一定是一条直径。

然后在一条点数为 $L$ 的直径上，能通过挂在直径上的某个点上得到的距离一定是在 $[\left \lfloor \frac{L}{2} \right \rfloor +1,L-1]$ 这个区间内。而且有且仅有 $L \bmod 2 +1$ 个点的最远距离是 $\left \lfloor \frac{L}{2}\right \rfloor$，最远距离在 $[\left \lfloor \frac{L}{2} \right \rfloor +1,L-1]$ 内的点数至少为 $2$。

上面这些条件都不难得到。在纸上画一条链，发现每一条链一定都需要满足后两个性质；然后在每个点上（除了链的端点）挂上一个点，就能发现这些挂上去的点的最远距离一定都满足第一个条件。然后用这些条件随便判断一下就行了。

${\rm Code}$：

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int __SIZE = 1 << 18;
char ibuf[__SIZE], *iS, *iT;

#define ge (iS == iT ? (iT = (iS = ibuf) + fread(ibuf, 1, __SIZE, stdin), (iS == iT ? EOF : *iS++)) : *iS++)
#define ri read_int()
#define rl read_ll()
#define FILE(s) freopen(s"in", "r", stdin), freopen(s"out", "w", stdout)
#define ERROR return puts("Impossible"), 0

template<typename T>
inline void read(T &x) {
	char ch, t = 0; x = 0;
	while(!isdigit(ch = ge)) t |= ch == '-';
	while(isdigit(ch)) x = x * 10 + (ch ^ 48), ch = ge;
	x = t ? -x : x;
}
inline int read_int() { int x; return read(x), x; }
inline ll read_ll() { ll x; return read(x), x; }

template<typename T>
inline void chkmax(T&a, T b) { a = a > b ? a : b; }

int c[110];
int mx;

int main() {
#ifdef LOCAL
	FILE("");
#endif

	int n = ri;
	for(int i = 1; i <= n; i++) {
		int x = ri;
		++c[x];
		chkmax(mx, x);
	}

	int mi = (mx + 1) >> 1;
	for(int i = mx; i > mi; --i) {
		if(c[i] < 2) ERROR;
		n -= c[i];
	}
	if(c[mi] != 1 + (mx & 1) || n != c[mi]) ERROR;
	puts("Possible");
	return 0;
}
```

---

### 题解 5：题解：AT_agc005_c [AGC005C] Tree Restoring

- 作者：EricShuN（UID 1200401）
- 发布时间：2026-09-30 17:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sgg3zrre

## 题意
构造一棵树，满足顶点 $i$ 到距离它最远的顶点的距离为 $a_i$。
## 思路
不妨令 $maxx=\max {a_i}(1\leq i\leq n)$，$minn=\min {a_i}(1\leq i\leq n)$

显然 $maxx$ 就是构造的树的直径。那么我们先构造出一条长度为 $maxx$ 的链。设这条链上的节点数为 $maxx+1$。

若 $a_i=minn$ 那么，$i$就应该是在这条链的中点。

如果 $(maxx+1)\mod2=0$ 说明这条链有两个中点，否则是一个。

然后考虑所有的不是中点的顶点 $i$。
::::info[图片]
![](https://cdn.luogu.com.cn/upload/image_hosting/p4xigay7.webp)
::::

这条链上每个顶点内的数字表示它到距离自己最远的顶点的距离。

不难发现，在每种距离在这条链上都是有两个节点的~~中点单独考虑~~。所以如果一个 $a_i$ 出现次数少于两次，那么非法。

当一个 $a_i$ 出现的次数大于两次，那么就需要挂在这条链外。例如对于当前链有三个 $a_i=3$。那就这样挂：
::::info[图片]
![](https://cdn.luogu.com.cn/upload/image_hosting/2ef5mop8.webp)。
::::
## 实现
先求出 $maxx$ 与 $minn$。

如果 $minn$ 比 $(maxx+1)/2$ 还要小，那么直接不合法，因为中点即 $(maxx+1)/2$ 是整棵树中距离自己最远顶点距离最小的。

然后用一个数组 $leit$。$leit_x$ 表示最开始的那条链中留给 $a_i=x$ 的数量。

然后去遍历 $a$。对于一个 $a_i$，
- 若 $leit_{a_i}$ 不为零，说明还明链上还有位置，直接放即可，并将 $leit_{a_i}$ 减一。
- 若 $leit_{a_i}$ 为零，说明没有位置了，只能挂在链的外面了，此时设置一个 $die$ 变量表示已经挂在链外的点的数量。若 $die+1\leq n-(maxx+1)$ 则挂在链外，否则你的节点不够用了，不合法。以防有人不懂：$n-(maxx+1)$ 就是总节点树减去开始的链上的节点树，即你可以挂在链外的节点数。
::::info[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n;
int a[105],leit[105];
signed main(){
	cin>>n;
	int countone=0,maxx=0,countnotwo=0,minn=LLONG_MAX;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		maxx=max(maxx,a[i]);
		minn=min(minn,a[i]);
	}
	int lian=maxx+1;
	int res=n-lian;
	int die=0;
	if(maxx%2==0) leit[minn]=1;
	else leit[minn]=2;
	if(minn<lian/2){
		cout<<"Impossible";
		return 0;
	}
	for(int i=minn+1;i<=maxx;i++){
		leit[i]=2;
	}
	for(int i=1;i<=n;i++){
		if(leit[a[i]]){
			leit[a[i]]--;
		}
		else{
			if(a[i]==minn){
				cout<<"Impossible";
				return 0;
			}
			if(die+1<=res) die++;
			else{
				cout<<"Impossible";
				return 0;
			}
		}
	}
	cout<<"Possible"; 
	return 0;
}
```
::::

---

### 题解 6：题解：AT_agc005_c [AGC005C] Tree Restoring

- 作者：Merlinkkk（UID 815386）
- 发布时间：2026-06-17 23:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jjmo5sfl

设 $d_i$ 表示离 $i$ 最远的点的距离。

结论1：距离一个点最远的点一定在直径的端点。

结论2：$d_i$ 最小的点一定是直径的中心（直径的中点，可能有两个，要分类讨论）。

来做这道题，设直径端点为 $u, v$，直径长度为 $L$。

$d$ 从中点向两边的距离递增。

若 $L$ 是偶数则存在一个中点，否则有两个。

由结论2，我们可以得知直径中点的 $d_{mid}$。

而从 $d_{mid} + 1$ 到 $L$ 的每个数 $i$，要满足至少两个点的 $d$ 等于 $i$。
我们还要保证不存在 $d_x < d_{mid}$。
由于直径中点数量小于等于 2，所以要根据 $L$ 的奇偶性判断。

剩下的点一定能匹配吗？确实能。
对于一个点它的 $d$ 值为 $d_0$，就把他接到直径上距离 $mid$ 为 $d_{0} - d_{mid} - 1$ 的点就行。

代码：
```
#include <bits/stdc++.h>

using namespace std;

const int N = 1e5 + 10;

  

int mx = 0, mn;

int a[N], cnt[N];

bool check() {

    mn = mx / 2 + (mx % 2);

    if(!(mx % 2) && cnt[mn] != 1) {

        return 0;

    }

    if(mx % 2 && cnt[mn] != 2) {

        return 0;

    }

    for(int i = mx; i >= mn + 1; i--) {

        if(cnt[i] < 2) return 0;

    }

    for(int i = mn - 1; i >= 0; i--) {

        if(cnt[i]) return 0;

    }

    return 1;

}

signed main() {

    int n;

    cin >> n;

    for(int i = 1; i <= n; i++) {

        cin >> a[i];

        cnt[a[i]]++;

        mx = max(mx, a[i]);

    }

    cout << (check() ? "Possible" : "Impossible");

    return 0;

}
```

---

### 题解 7：题解：AT_agc005_c [AGC005C] Tree Restoring

- 作者：lyc2049（UID 397537）
- 发布时间：2025-12-29 20:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z4u3b372

# 前言
为什么一道远古题会跑来写题解呢？因为判掉了一个细节 Wa 了好多发，最后终于想到了就想来写一篇题解（感谢管理员！）。

# 正题
在所有 $a_i$ 中，最先发现最有特色的应该是那些最大的 $a_i$ ，因为根据题目描述，这些最大的 $a_i$ 就是直径。记直径为 $d$，我们任取两个满足 $a_i = d$ 的点作为直径端点，那么会出现一条链，这条链上包含了所有合法的 $a_i$ 取值，为 $[ \lceil \frac{d}{2} \rceil,d ]$，那么如果当前给出的 $a$ 序列可以满足产生这一条链，那么其他的点挂在这一条链上恰当的位置即可。

接下来考虑如何判断是否有这一条链。需要对链长的奇偶性进行分类讨论，记 $cnt_i$ 表示 $a_j = i$ 的 $j$ 的个数：
- 链长为奇数。那么总共有偶数个点，因此对于 $\forall i, i \in [\lceil \frac{d}{2} \rceil,d] $，有 $cnt_i \ge 2 $，且 $ cnt_{\min{a_i}} = 2$。
- 链长为偶数。那么总共有奇数个点，与上面的情况唯一不同在于 $cnt_{\min{ a_i }} = 1$。

然后有一些 corner case 需要处理。首先判断 $\min_{a_i} \ge d$ 是否成立。然后需要特判菊花的情况，具体详见代码。

# 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=110;
int n,a[N],cnt[N];

signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++) cin>>a[i],cnt[a[i]]++;
    int mn=0,lenmx=0;
    for(int i=1;i<=n;i++){
        if(!mn||a[mn]>a[i]) mn=i;
        lenmx=max(lenmx,a[i]);
    }
    if(a[mn]*2<lenmx){cout<<"Impossible"<<endl; return 0;}
    if(a[mn]==1){
        if(n==2){
            if(a[3-mn]==1) cout<<"Possible"<<endl;
            else cout<<"Impossible"<<endl;
        }
        else{
            for(int i=1;i<=n;i++)
                if(i!=mn&&a[i]==1){cout<<"Impossible"<<endl; return 0;}
            cout<<"Possible"<<endl;
        }
        return 0;
    }
    if(lenmx&1){
        for(int i=lenmx;i>=a[mn];i--)
            if(cnt[i]<2){cout<<"Impossible"<<endl; return 0;}
        if(cnt[a[mn]]!=2){cout<<"Impossible"<<endl; return 0;}
    }
    else{
        for(int i=lenmx;i>a[mn];i--)
            if(cnt[i]<2){cout<<"Impossible"<<endl; return 0;}
        if(cnt[a[mn]]!=1){cout<<"Impossible"<<endl; return 0;}
    }
    cout<<"Possible"<<endl;
    return 0;
}
```

---

### 题解 8：题解：AT_agc005_c [AGC005C] Tree Restoring

- 作者：Zhl2010（UID 1049425）
- 发布时间：2025-12-15 13:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j8ju59dm

[AT_agc005_c [AGC005C] Tree Restoring](https://www.luogu.com.cn/problem/AT_agc005_c)。

细节太多了。

看到这道题会想到直径，因为一个点到离他最远的点一定是直径的端点。

然后只需要找到直径的长度，不符合要求的情况有太短，太少。

- 判断中间路径是否至少有两个点的权值为这个。
- 判断 `mn` 不能超过 `mx` 的一半。
- 判断中心，只能有一种情况。

## 代码
```cpp
#include<bits/stdc++.h>
/*
1.判断 mn 不能超过 mx 的一半 
2.判断中心，只能有一种情况 

*/
using namespace std;
int n,a[110];
int mx=0,t[110];

int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n;
	int mn=1e9;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		mx=max(mx,a[i]);
		mn=min(mn,a[i]);
		t[a[i]]++;
	}
	if(mn<(mx+1)/2){
		cout<<"Impossible"<<endl;
		return 0;
	}
	if(mx%2==1){
		for(int i=mx;i>=(mx+1)/2;i--){
			if(t[i]<2){
				cout<<"Impossible"<<endl;
				return 0;
			}
		}
		if(t[(mx+1)/2]!=2){
			cout<<"Impossible"<<endl;
			return 0;
		}
	}
	if(mx%2==0){
		for(int i=mx;i>mx/2;i--){
			if(t[i]<2){
				cout<<"Impossible"<<endl;
				return 0;
			}
		}
		if(!t[mx/2]||t[mx/2]>1){
			cout<<"Impossible"<<endl;
			return 0;
		}
	}
	puts("Possible");
	return 0;
}

```

---

### 题解 9：题解：AT_agc005_c [AGC005C] Tree Restoring

- 作者：Tomwsc（UID 1418967）
- 发布时间：2025-10-27 21:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/aeuq13da

好水的题……

## 思路

看到最长距离容易想到树的直径。于是先把最长的两个点拉出来搞成一条直径。如果只有一个最长的点就显然不行了。

接下来注意到最短的距离一定是直径中间的那一个或两个点。具体地说，设最大值为 $maxn$、最小值为 $minn$，如果 $maxn$ 为奇数，则 $maxn = minn\times 2 - 1$，否则 $maxn=minn\times 2$。如果 $maxn$ 不满足这个条件，则无解。

观察发现这条直径上必然出现了 $(minn, maxn]$ 这个区间内的每一个数，且每个数出现了至少两遍，所以如果数不连续，则显然无解。最后考虑怎样把剩下的点连到这条直径上，只需要找到一个直径上的点使得该点到直径端点的最长距离为剩下要连的点的距离减一，然后连上去即可。因为一个点可以有无数个子节点，所以必然有解。

## 代码

::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ld = long double;
using ull = unsigned long long;
using i128 = __int128;

using PII = pair<int, int>;
using PLL = pair<ll, ll>;

void solve() {
	int n;
	int minn = INT_MAX, maxn = INT_MIN, cnt = 0;
	cin >> n;
	vector<int> a(n), tot(n);
	for (int i = 0; i < n; i++) {
		cin >> a[i];
		tot[a[i]]++;
		maxn = max(maxn, a[i]);
		if (minn > a[i]) {
			cnt = 1;
			minn = a[i];
		} else {
			cnt++;
		}
	}
	if (maxn % 2 == 0 && minn * 2 != maxn) {
		cout << "Impossible";
		return;
	} else if (maxn % 2 == 1 && minn * 2 - 1 != maxn) {
		cout << "Impossible";
		return;
	}
	if (maxn % 2 == 0 && tot[minn] != 1) {
		cout << "Impossible";
		return;
	} 
	if (maxn % 2 == 1 && tot[minn] != 2) {
		cout << "Impossible";
		return;
	}
	for (int i = minn; i <= maxn; i++) {
		if (!tot[i]) {
			cout << "Impossible";
			return;
		}
		if (i != minn && tot[i] == 1) {
			cout << "Impossible";
			return;
		}
	}
	cout << "Possible";
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int t = 1;
	while (t--) {
		solve();
	}
	return 0;
}
```
::::

---

### 题解 10：题解：AT_agc005_c [AGC005C] Tree Restoring

- 作者：lizexuanaibiancheng（UID 1061947）
- 发布时间：2024-04-15 21:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wdsrnmda

首先，我们可以很明显的知道，$\max_{i=1}^{n}a_i$ 就为树的直径的长度（后面记为 $len$），所以我们画图可以知道，直径上的点的 $a_i$ 一定在 $[\lceil \frac{len}{2} \rceil \dots len]$。

我们可以分情况讨论：

+ $len$ 为偶数，那么则有 $2$ 个 $a_i$ 为 $len$，$2$ 个 $a_i$ 为 $(len-1) \dots 1$ 个 $a_i$ 为 $\frac{len}{2}$

+ $len$ 为奇数，那么则有 $2$ 个 $a_i$ 为 $len$，$2$ 个 $a_i$ 为 $(len-1) \dots 2$ 个 $a_i$ 为 $\lceil \frac{len}{2} \rceil$

我们发现，除了 $len$ 为偶数多了一个 $\frac{len}{2}$ 以外都一样，都从 $\lfloor \frac{len}{2} \rfloor +1$ 开始到 $len$，所以代码也很好写：
```cpp
for(int i = (len >> 1)+1;i <= len;++i){ // 从 len/2+1 开始循环到 len
	cut[i] -= 2; // cut 为桶数组
	if(cut[i] < 0) return puts("Impossible"),0; // 不满足
}
if(!(len&1)){ // 特判偶数的情况
	cut[len/2]--;
	if(cut[len/2] < 0) return puts("Impossible"),0;	
}
```

接下来，我们从画的图可以知道，直径上挂的点的 $a_i$ 一定比直径上 $a_i$ 的大，如果有小于等于的它，那一定不会成一棵树。

通过前面的代码，我们知道，直径上的点最小的 $a_i$  为$\lceil \frac{len}{2} \rceil$，所以只需要判断是否小于这个值即可。

代码也非常简单：
```cpp
for(int i = 0;i <= (len+1) >> 1;++i){
	if(cut[i]) return puts("Impossible"),0;
}
```

总代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 110;
int cut[N],n,len;
inline int read(){ // 快速读入
	int res = 0;bool f = 1;char c = getchar();
	while(c < '0' || c > '9'){
		if(c == '-') f = -1;
		c = getchar();
	}
	while(c >= '0' && c <= '9'){
		res = (res << 3) + (res << 1) - '0' + c;
		c = getchar();
	}
	return (f ? res : -res);
}
int main(){
	n = read();
	for(int i = 1,a;i <= n;++i){
		a = read();
		cut[a]++;
		len = max(len,a);
	} // 用桶存储所有的值，并求出直径
	for(int i = len/2+1;i <= len;++i){
		cut[i] -= 2;
		if(cut[i] < 0) return puts("Impossible"),0;
	} // 判断直径
	if(!(len&1)){
		cut[len/2]--;
		if(cut[len/2] < 0) return puts("Impossible"),0;	
	} // 特判 len 为偶数
	for(int i = 0;i <= (len+1) >> 1;++i){
		if(cut[i]) return puts("Impossible"),0;
	} // 判断其他点
	puts("Possible"); // 满足条件
	return 0;
}
```

---

### 题解 11：AT_agc005_c [AGC005C] Tree Restoring 题解

- 作者：Naro_Ahgnay（UID 399674）
- 发布时间：2022-10-20 19:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/d3hf77ny

## 题目大意
给定一个长度为 $n$ 的序列，问是否存在一棵树，对于每一个点 $i(1≤i≤N)$，在树中离它距离最远的点与它的距离恰好等于 $a_i$。

## 思路
关于树的问题，应该要想到树的直径。

我们一步一步考虑不合法的情况。

+ 对于 $i$，当 $a_i$ 最大时 $i$ 肯定是直径的一个端点，所以当这样的 $i$ 只有一个时肯定不合法。

+ 从直径的两端向内考虑，最里面点的 $a_i$ 肯定需要满足 $a_i≥\lfloor \frac{\max a+1}{2}\rfloor$，所以 $\min a≥\lfloor \frac{\max a+1}{2}\rfloor$。

+ 发现当 $\max a$ 为奇数时，直径最里面的点只有一个； $\max a$ 为偶数时，直径最里面的点只有两个。除了最里面的点其他长度的 $a_i$ 需要满足至少有两个。

+ 用桶记录每个长度的点的数量，检验上一点的条件是否满足即可。

## code
```cpp
#include<bits/stdc++.h>
using namespace std;
int t,n,ma,d;
int a[101],b[101];
bool bo;
int main()
{
	scanf("%d",&n);
	memset(b,0,sizeof(b));
	ma=-1,bo=1;
	for(int i=1;i<=n;i++)
	{
		scanf("%d",&a[i]);
		b[a[i]]++;
		if(a[i]>ma) ma=a[i];
	}
	d=ma+1>>1;
	for(int i=1;i<d;i++) 
		if(b[i]) {bo=0;break;}
	if(!bo) {puts("NO");continue;}
	if((ma&1)&&b[d]!=2) {puts("NO");continue;}
	if(!(ma&1)&&b[d]!=1) {puts("NO");continue;}
	for(int i=d+1;i<=ma;i++) 
		if(b[i]<2) {bo=0;break;}
	if(!bo) {puts("NO");continue;}
	puts("Yes");
	return 0;
}

```

---

### 题解 12：AT2061 [AGC005C] Tree Restoring（题解）

- 作者：Leap_Frog（UID 44805）
- 发布时间：2021-07-19 21:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/aq1ltzgi

### P.S.
阳间题，可惜我是大傻逼。    

### Solution.
首先，树有一条直径，直径上的端点权值必定最大，所以我们找出最大值，然后就可以找到树的直径了。  
然后，它必定有一些节点，它的权值分别是 $\{k,k-1,...k-1,k\}$。  
我们把这些点去掉，剩下的点就相当于在这条链上挂节点。  
然后必定满足剩下的任意一个节点的权值都大于等于中间节点的权值。  
而且如果大于等于中间节点权值，且因为找到最大值了，所以它必定小于等于最大值。  
所以必然存在一个节点，它的权值是所需要权值减一，新加入节点挂它下面即可。  
然后就做完了，什么中点的啦权值的啦手摸手摸就好了啦。  

### Coding.
```cpp
//是啊，你就是那只鬼了，所以被你碰到以后，就轮到我变成鬼了{{{
#include<bits/stdc++.h>
using namespace std;typedef long long ll;
template<typename T>inline void read(T &x)
{
	x=0;char c=getchar(),f=0;
	for(;c<48||c>57;c=getchar()) if(!(c^45)) f=1;
	for(;c>=48&&c<=57;c=getchar()) x=(x<<1)+(x<<3)+(c^48);
	f?x=-x:x;
}/*}}}*/
int n,a[1005],tn[1005];
signed main()
{
	read(n);for(int i=1;i<=n;i++) read(a[i]),tn[a[i]]++;
	int mx=0;for(int i=1;i<=n;i++) mx=max(mx,a[i]);
	if(!(mx&1)) tn[mx>>1]--;
	for(int i=(mx>>1)+1;i<=mx;i++) tn[i]--,tn[i]--;
	for(int i=1;i<=mx;i++) if(tn[i]<0) return puts("Impossible"),0;
	int mn=1e9;for(int i=1;i<=n;i++) if(tn[i]) {mn=i;break;}
	if(mn<=((mx+1)>>1)) return puts("Impossible"),0;else return puts("Possible"),0;
}
```

---

### 题解 13：题解 AT2061 【Tree Restoring】

- 作者：sky_of_war（UID 13290）
- 发布时间：2019-04-18 22:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kkry5jrv

没什么人来写题解吗。。
树上一个点的最远点，一定是直径的两个端点之一。所以首先我们找出直径的长度$L$。
然后分为两类：
 - $L$是偶数，那么$a_i=\frac{L}{2}$的点只能有一个，$\frac{L}{2} <  a_i \leq L$的点至少要有两个，如果有更多，则可以通过连接直径上$a_j=a_i-1$的点$j$来达成目标。而$a_i< \frac{L}{2}$的点不能存在。
 - $L$是奇数，那么$a_i=\lceil \frac{L}{2} \rceil$的点只能有两个，$\lceil \frac{L}{2} \rceil <a_i \leq L$至少有两个，$a_i < \lceil \frac{L}{2} \rceil$不能存在。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int MAXN = 1e2 + 10;
int a[MAXN], b[MAXN];
int n, mx = 0;
template <class T>
inline void _read(T &x)
{
	x = 0;
	char t = getchar();
	while (!isdigit(t) && t != '-') t = getchar(); 
	if (t == '-')
	{
		_read(x);
		x *= -1;
		return ;
	}
	while (isdigit(t))
	{
		x = x * 10 + t - '0';
		t = getchar();
	}
}
int main()
{
	_read(n);
	for (int i = 1; i <= n; ++i) _read(a[i]), mx = max(mx, a[i]), ++b[a[i]];
	if(mx & 1)
	{
		for(int i = mx; i >= (mx + 1) / 2; --i)
			if(b[i] < 2)
			{
				puts("Impossible");
				return 0;
			}
		for(int i = 1; i < (mx + 1) / 2; ++i)
			if(b[i])
			{
				puts("Impossible");
				return 0;
			}
		if(b[(mx + 1) / 2] > 2)
		{
			puts("Impossible");
			return 0;
		}
	}
	else
	{
		for(int i = mx; i > mx / 2; --i)
			if(b[i] < 2)
			{
				puts("Impossible");
				return 0;
			}
		for(int i = 1; i < mx / 2; ++i)
			if(b[i])
			{
				puts("Impossible");
				return 0;
			}
		if(b[mx / 2] != 1)
		{
			puts("Impossible");
			return 0;
		}
	}
	puts("Possible");
	return 0;
}

```

---

### 题解 14：题解：AT_agc005_c [AGC005C] Tree Restoring

- 作者：lw393（UID 1033990）
- 发布时间：2025-12-20 08:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gub5odsg

唐题。

构造方案就是直接考虑建出直径，然后在直径上的点挂单点。

这里我们需要对直径长度做奇偶讨论中心点。

长度为偶数，显然中心点有且仅有两个；长度为奇数，中心点仅有一个。中心点的 $a_{cen} = \lceil\frac{\max a}{2}\rceil$。

然后再看非中心点。我们知道直径上的点的 $a$ 连续，而且会出现至少两次。用这个来判断就能对了。

因为对于非直径上的点，若它的 $a_i = x$，我们只需要找到 $a_j = x-1$，然后挂上去即可。

还有就是，一定不能出现比中心点的 $a$ 还要小的！

```cpp
#include<bits/stdc++.h>
using namespace std;

void solve() {
	int n; cin >> n;
	vector<int> a(n + 1);
	for(int i = 1; i <= n; i++) cin >> a[i];
	int maxn = *max_element(a.begin(), a.end());
	int limit = (maxn + 1) / 2; // cout << limit << '\n'; // 中心点
	map<int, int> mp;
	for(int i = 1; i <= n; i++)
		mp[a[i]]++;
	if(mp[1] > 1 && n > 2) { cout << "Impossible\n"; return; }
	for(int i = maxn; i >= limit + 1; i--)
		if(mp[i] < 2) { cout << "Impossible\n"; return; }
	if(maxn % 2 == 1) {
		if(mp[limit] != 2) { cout << "Impossible\n"; return; }
	} else {
		if(mp[limit] != 1) { cout << "Impossible\n"; return; }
	}
	for(int i = limit - 1; i >= 1; i--)
		if(mp[i]) { cout << "Impossible\n"; return; }
	cout << "Possible\n";
}

int main() {
	int t = 1;
	//cin >> t;
	while(t--) {
		solve();
	}
	return 0;
}
```

---

### 题解 15：题解：AT_agc005_c [AGC005C] Tree Restoring

- 作者：Jerrycyx（UID 545986）
- 发布时间：2025-08-28 15:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0dzkuemq

首先有这样一个重要结论：

> **一棵树上如果所有边权都为正数，那么对于任何一个顶点，距离它最远的点一定是直径的一端**
>
> 补充：如果直径不止一条，而目前只知道一条直径。那么对于树上任意一个顶点，距离它最远的点中至少有一个是你已找到的那条直径的端点。

上述结论证明参考：**[树的直径#过程 - OI Wiki](https://oi-wiki.org/graph/tree-diameter/#%E8%BF%87%E7%A8%8B)**

----------

在此题中，可以看作所有边权都是 $1$，是正数，所以上述结论显然成立。

于是我们可以先把一条直径（设 $x,y$ 表示直径两端）找出来，这条直径两端的 $a$ 值一定是最大且相等的，因此我们就得到了第一条判定：

+ 如果 $a$ 的最大值只有一个，那么 `Impossible`。

这样，原题面就可以转化成：是否能构建一棵树，使得对于任意顶点 $i$，$\max(D(i,x), D(i,y)) = a_i$（其中 $D$ 表示两点间距离）。

确定了 $x,y$ 以后，$x$ 到 $y$ 路径（即直径）上的顶点是一定要补全的，我们把图画出来：

![](https://cdn.luogu.com.cn/upload/image_hosting/87j1zfc4.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/5ta4fghe.png)

设直径长度为 $d=D(x,y)=\max_{i=1}^{n}\{a_i\}$，直径半长为 $h=\lceil\frac{d}{2}\rceil$，同时 $h$ 也是直径上最小的 $a$ 值。

可以看到：对 $a$ 值恰好为 $h$ 的点（上图中的绿色值点）的需求根据 $d$ 的奇偶性不同，$d$ 是偶数时需要一个，而 $d$ 是奇数时需要两个。

其余红色值点的 $a$ 值位于 $(h,d)$ 范围中，所需一律为两个。如果把直径端点也算作红色值点，那么也就是范围 $(h,d]$ 中的点都需要有至少两个。

+ 如果存在 $v \in (h,d]$，使得 $a$ 值等于 $v$ 的点数量小于 $2$，那么 `Impossible`；

+ 如果 $a$ 值等于 $h$ 的点数量在 $d$ 为偶数时小于 $1$ 个，或者在 $d$ 为奇数时小于 $2$ 个，那么 `Impossible`。

于是我们得到了一条光秃秃的链作为直径，接下来考虑将剩下的点全部加入树上。

可以发现，$a$ 值在 $(h,d]$ 范围内的点都可以在树上通过直接和直径相连来满足条件。还是以上面第二张图举例：

![](https://cdn.luogu.com.cn/upload/image_hosting/5ta4fghe.png)

对于 $a$ 值在 $(4,7]$ 范围内的点：将点接在 $3$、$4$ 号点上可以保证最远点距离为 $5$；接在 $2$、$5$ 号点上可以保证为 $6$，接在 $1$、$6$ 号点上可以保证为 $7$。

由于先前选取直径时 $d$ 已经是 $a$ 的最大值了，所以不存在 $a_i > d$，那么只需要考虑 $a_i \le h$ 的情况了。

而在上图中显然无法找到任何一个位置使得 $\max(D(i,x), D(i,y)) \le h$（绿色值点，即径心就已经是唯一/唯二的最小 $a$ 值点，比它们还小的不可能合法地挂在这条直径上）。

+ 若直径构造完毕后，还存在 $a_i \le h$，那么 `Impossible`。

然后就把这题做出来了，代码没有任何实现难度：

```cpp
#include <iostream>
using namespace std;

constexpr int MAXN = 105;
int n, a[MAXN], cnt[MAXN];

int main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr), cout.tie(nullptr);
	
	cin >> n;
	for (int i = 1; i <= n; i++)
	{
		cin >> a[i];
		cnt[a[i]]++;
	}
	auto Solve = [&]()
	{
		int d = 0;
		for (int i = n - 1; i >= 1; i--)
		{
			if (cnt[i] == 1) return false;
			if (cnt[i] >= 2) { d = i; break; }
		}
		int h = (d + 1) >> 1;
		cnt[h] -= (d & 1) ? 2 : 1;
		if (cnt[h] < 0) return false;
		for (int i = h + 1; i <= d; i++)
		{
			if (cnt[i] >= 2) cnt[i] -= 2;
			else return false;
		}
		for (int i = 1; i <= h; i++)
			if (cnt[i]) return false;
		return true;
	}; //lambda 表达式，相当于在函数内定义函数
	cout << (Solve() ? "Possible" : "Impossible") << '\n';
	return 0;
}
```

---

### 题解 16：题解：AT_agc005_c [AGC005C] Tree Restoring

- 作者：Conan15（UID 565040）
- 发布时间：2025-02-18 20:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ixs8qlnt

既然是树，容易想到先构造一条链作为直径。\
如何找直径？显然对于一个直径端点，距离它最远的点是另一个直径端点。所以找出 $i,j$ 使得 $a_i = a_j = \max\limits_{k=1}^{n} a_k$ 即可。\
后面就简单了，考虑对直径长度 $t$ 进行奇偶讨论：

- 若 $t$ 是奇数:
    - 则中间那个点显然只能容纳一个数。因为无论你在哪里加边，都不可能让 $a$ 值与中间那个点相等。
    - 其它点必须有 $\geq 2$ 个点可以填，因为直径关于中心点对称。
- 若 $t$ 是偶数：
    - 中间两个点显然只能各容纳一个数，其它点必须 $\geq 2$。
    - 与上面同理。

为什么这样是对的？\
显然如果其它点容纳数量 $=2$，那么就成功构造出一条链。\
那么多余的点不是向这条链对应的位置连边就好了吗？

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 115;
int n, a[N];
int Max, c, cnt[N];
int main() {
    scanf("%d", &n);
    for (int i = 1; i <= n; i++) {
        scanf("%d", &a[i]);
        if (Max < a[i]) Max = a[i], c = 1;
        else if (Max == a[i]) c++;
    }
    for (int i = 1; i <= n; i++) cnt[a[i]]++;
    if (cnt[1] > 1 && n > 2) return puts("Impossible"), 0;
    if (Max & 1) {
        int mn = (Max + 1) >> 1;
        bool flag = (cnt[mn] == 2);
        for (int i = mn + 1; i <= Max; i++) flag &= (cnt[i] >= 2);
        puts(flag ? "Possible" : "Impossible");
    } else {    //中间的只能出现一次
        int mn = Max >> 1;
        bool flag = (cnt[mn] == 1);
        for (int i = mn + 1; i <= Max; i++) flag &= (cnt[i] >= 2);
        puts(flag ? "Possible" : "Impossible");
    }
    return 0;
}
```

---

### 题解 17：题解：AT_agc005_c [AGC005C] Tree Restoring

- 作者：SunburstFan（UID 569437）
- 发布时间：2025-01-20 14:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/26pvgjrs

### C - Tree Restoring

#### 题目大意

有一个长度为 $N$，$a_1, a_2, ..., a_N$ 的整数序列，判断是否存在这样一棵树：

树上有 $N$ 个顶点，编号为 $1$ 到 $N$，假设每条边的长度为 $1$，对于每个 $i = 1,2,...,N$，顶点 $i$ 与离它最远的顶点之间的距离为 $a_i$。

#### 解题思路

考虑将最长距离直接拆成一条链，然后讨论其中点的位置与个数，记录下 $a_i$ 中的最小和最大值，进行极值判断。

还要对中点的个数进行判断，偶数长度的链，有两个中点，奇数长度的链，有一个中点，如果不对，说明不可行。

其次，我们注意到中点两边的点的中点个数应该大于 $2$。

`check` 函数：

```cpp
void check(vector<int> &f,int Max){
	for(int i=(Max+1)/2+1;i<=Max;i++){	
		if(f[i]<2){	
			cout<<"Impossible\n";
			return ;
		}
	}
	cout<<"Possible\n";
}
```

```cpp
int maxn=0,minn=1<<30;

vector<int> a(n+5),f(n+5,0);
for(int i=1;i<=n;i++){
    cin>>a[i];
    f[a[i]]++;
    maxn=max(maxn,a[i]);
    minn=min(minn,a[i]);
}

if(minn<(maxn+1)/2){
    cout<<"Impossible\n";
    return 0;
}

if(maxn&1){						
    if(f[(maxn+1)/2]!=2){		
        cout<<"Impossible\n";	
        return 0;
    }
    check(f,maxn);
}
else {				
    if(f[maxn/2]!=1){			
        cout<<"Impossible\n";
        return 0;
    }
    check(f,maxn);
}
```

---

### 题解 18：[AGC005C] Tree Restoring 题解

- 作者：win114514（UID 1067102）
- 发布时间：2023-08-21 16:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rtwnyofc

[更好的阅读体验](https://www.cnblogs.com/Al-lA/p/17646370.html)。

比较简单的题。

### 思路

我们可以把一棵树抽象成一条极长的链上挂了很多的点。

观察这样的树的性质。

除去中间的每一个 $dis$ 至少有两个点的 $a_i=dis$。

考虑这条链的长度为 $s$。

那么对于中间的点，我们可以分两种情况讨论。

1. $s$ 为偶数

    那么我们必然要求在中间的权值只有一个。

    否则无法构成一棵树。

2. $s$ 为奇数

    与偶数类似。

    那么我们必然要求在中间的权值有且仅有两个。

那么我们只需要把这几种情况判断一下即可。

### Code

[AC记录](https://atcoder.jp/contests/agc005/submissions/44694350)。

---

### 题解 19：AT_agc005_c 题解

- 作者：xiaoyang111（UID 890311）
- 发布时间：2024-04-20 11:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bb4gacbf

### 前言

[题目传送门。](https://www.luogu.com.cn/problem/AT_agc005_c)

构造题。

### 题解

#### 思路

距离序列中每个数是离这个点最远点的距离，通过最远，不难想到直径。

那么我们朝着直径这个方向思考。

通过手玩样例，可以先构造出一条直径，直径两个端点是距离序列最远的两个点。

那么直径中间的点呢？就直接拿距离序列上距离对应的点放在直径的中间，且除了中间的那个点的距离只有一个其他的距离都必须是成对出现的。

这样解释有点抽象，拿一个具体的例子解释。就像距离序列是 `5 4 3 3 4 5`，画成图就是这样。

![](https://cdn.luogu.com.cn/upload/image_hosting/zeyoniuq.png)

如果直径都构造不出来，那么直接无解。

直径的部分解决了，接下来解决多的点。

我们可以把点直接挂在这条链上的一个点上面，像距离序列 `5 4 3 3 4 5 4 5 4 4` 的话图可以搞成下面这样。

![](https://cdn.luogu.com.cn/upload/image_hosting/awk70vhq.png)

如果一个点过于小的话实在没地方放就无解。

那么我们直接开个桶用来构造直径和是否有过于小的点，如果不能构造直径或者有过于小的点就说明无解，否则有解。

#### 代码

下面是代码。

```cpp
#include <iostream>
#include <vector>
#include <unordered_map>
#include <cmath>
using namespace std;
int main(){
	int n;
	cin >> n;
	unordered_map<int,int> m;//桶
	int a;
	int mx=-1;
	for (int i=0;i<n;++i){
		scanf("%d",&a);
		mx=max(mx,a);
		m[a]++;
	} 
	for (int i=0;i<=mx;++i){//构造直径
		--m[max(mx-i,i)];
	}
	for (int i=0;i<=n;++i){//如果构造不了直径
		if (m[i]<0){
			cout<<"Impossible"<<endl;
			return 0;
		}
	}
	for (int i=0;i<=ceil(1.0*mx/2.0);++i){//找距离小的点
		if (m[i]){
			cout<<"Impossible"<<endl;
			return 0;
		}
	}
	cout<<"Possible"<<endl;
	return 0;
} 
```

---

