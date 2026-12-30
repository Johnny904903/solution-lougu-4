# AT_joi2016yo_d JOI国のお散歩事情 (Walking in JOI Kingdom)

- 难度：提高+/省选−（difficulty=4）
- 标签：枚举
- 提供者：洛谷
- 时间限制：10000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joi2016yo_d

## 题目描述

JOI 国有一条足够长的东西走向的道路。视该道路为一条数轴，则王宫在原点（表示数 $0$ 的点）的位置上。道路沿线的位置上的数可以用 $a$ 来表示，如果 $a>0$ ，则该地点在王宫的东边，距王宫 $a$ 米远；如果 $a<0$ ，则该地点在王宫的西边，距王宫 $-a$ 米远。

这条道路的沿线有 $n$ 户人家，编号从西到东依次为 $1$ 到 $n$ 。记编号为 $i$ 的人家的位置为 $a_i$ ，则对于所有满足 $0<i<n$ 的整数 $i$ 来说， $a_i$ 永远比 $a_{i+1}$ 小。对于满足 $1≤i≤n$ 的所有整数 $i$ ，数据保证 $a_i≠0$ 且 $a_i$ 必为偶数。

近年来，在 JOI 国，国民运动不足已成为一大问题。在意国民健康的国王今天下令：“所有国民同时开始散步！”命令发出后，每位国民都会开始向正西或正东方向移动。

然而 JOI 国的国民相互之间已经非常熟悉。每当遇到其他国民时，他们都会停下来聊天。如果路过的其它国民看到有人在聊天，他也会停下来并加入进去。停下来聊天的国民再也不会开始走路。

JOI 国有 $q$ 位重要人物，第 $i$ 位重要人物住在编号为 $x_i$ 的人家。则对于所有满足 $0<i<q$ 的整数 $i$ 来说， $x_i$ 永远比 $x_{i+1}$ 小。

现在国王想了解这 $q$ 位人物 $t$ 秒后到了什么位置。请你帮国王编写程序，解决他的问题。

## 输入格式

输入 $(n+q+1)$ 行。

第一行：三个非负整数 $n,t,q$ ，相邻的两个正整数之间以单个空格隔开。

第二行到第 $(n+1)$ 行：每行两个整数，中间以单个空格隔开。第 $(i+1)$ 行的两个整数为 $a_i$ 和 $d_i$ ，其中 $a_i$ 为第 $i$ 户人家的位置， $d_i$ 为 $1$ 时表示国王下令后这户人家的人会往东走，为 $2$ 时表示国王下令后这户人家的人会往西走。

第 $(n+2)$ 行到第 $(n+q+1)$ 行：每行一个正整数。第 $(n+i+1)$ 行的整数为 $x_i$ ，表示询问第 $i$ 位人物在开始散步 $t$ 秒后的位置。

## 输出格式

输出 $q$ 行，每行一个整数，第 $i$ 行的整数表示第 $i$ 位重要人物的当前位置。

## 样例

### 样例输入 #1

```text
5 5 3
-8 1
-4 2
-2 2
4 2
10 1
1
3
5
```

### 样例输出 #1

```text
-6
-6
15
```

### 样例输入 #2

```text
7 18 5
-100 1
-56 2
-34 1
-30 1
-22 1
-4 2
18 2
1
3
4
5
7
```

### 样例输出 #2

```text
-82
-16
-13
-13
0
```

## 提示

对于全部的输入数据，保证：

- $1≤q≤n≤10^5$ ；
- $1≤t≤10^{18}$ ；
- $-10^{18}≤a_i≤10^{18}$ ，$0<d_i<3$ ；
- $1≤x_i≤n$ ；
- 所有输入都是整数。

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解AT_joi2016yo_d JOI国のお散歩事情

- 作者：Esol（UID 1345718）
- 发布时间：2025-11-26 21:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/07ecy6hv

## **[/tp AT\_joi2016yo\_d](https://www.luogu.com.cn/problem/AT_joi2016yo_d)** 及 [$\mathscr A\mathscr Tcoder$ 原题目](https://atcoder.jp/contests/joi2016yo/tasks/joi2016yo_d)

~~（蒟蒻第一篇题解不好见谅）~~

# 题意

给定人数 $n$、时间 $t$、查询数 $q$、**每人**初始位置 $a$ 与步行方向 $d$，其中 $d = 1$ 代表往正方向走，$d = 2$ 代表往负方向走。

要求输出步行 $t$ 秒后第 $x$ 人位置。

# 思路

记录第 $i$ 个人初始位置 $l_i$ 与步行后位置 $rl_i$，然后判断是否与会第 $i+1$ 位相遇，相遇则取第 $i$ 个人与第 $i+1$ 个人中点记录为聊天点 $point$（因为速度相同，易证相遇时两人路程相同）。

然后从第 $1$ 个人推到第 $n$ 个人，分 $5$ 种情况：

1. 在最开始往负方向走（及往左不停下）：\
   判断下一个人。
2. 往正方向走，并初始位置 $l$ 大于当前聊天点 $point$:\
   使用下一个聊天点 $point$。
3. 往正方向走，并步行后位置 $rl > point$：\
   将步行后位置 $rl$ 修改到聊天点 $point$ 位置。
4. 往负方向走，并步行后位置 $rl < point$：\
   将步行后位置 $rl$ 修改到聊天点 $point$ 位置。
5. 步行途中没有休息点或已经用完所有聊天点 $point$：\
   不处理 / 跳过。

:::success[[AC 记录（码风差见谅）](https://atcoder.jp/contests/joi2016yo/submissions/71243842)]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define fr1(i,a,b) for(int (i)=(a);(i)<=(b);(i)++)
const int maxn=1e5+5;
namespace Esol{
	int n,q,rp=1,mp;//mp为聊天点的个数
	long long t,point[maxn];
	struct{
		long long l,rl;
		int forward;
	}people[maxn];
	void main(){
		cin>>n>>t>>q;
		fr1(i,1,n)cin>>people[i].l>>people[i].forward,people[i].rl=people[i].l+(people[i].forward==1?1:-1)*t;//边输入边计算移动后位置
		fr1(i,1,n-1)if(people[i].rl>people[i+1].rl)point[rp++]=(people[i].l+people[i+1].l)/2;//存储休息点
//		fr1(i,1,rp-1)cout<<"#"<<point[i]<<"\n";
		mp=rp,rp=1;
		fr1(i,1,n){
			if(people[i].l<point[rp]&&people[i].forward==2)continue;//情况1
			if(people[i].l>point[rp]&&people[i].forward==1)rp++;//情况2

			if(rp>=mp)break;//情况5
//			cout<<"#"<<people[i].l<<" "<<people[i].rl<<" ";
			if(people[i].forward==1&&people[i].rl>point[rp])people[i].rl=point[rp];//情况3
			if(people[i].forward==2&&people[i].rl<point[rp])people[i].rl=point[rp];//情况4
//			cout<<people[i].l<<" "<<people[i].rl<<"\n";
		}
		int p;
		fr1(i,1,q)cin>>p,cout<<people[p].rl<<"\n"; //输出被查询人的最终位置
		return;
	}
} 
int main(){
	cin.tie(0),cout.tie(0)->sync_with_stdio(0);
	int T=1;
	while(T--)Esol::main();
	return 0;
}


```
:::

## 补充

1. 第一次只判断与下一人是否相遇是为了确定聊天点而非修改位置，易证当第 $i$ 人方向为正且第 $i+1$ 人方向为负时产生聊天点。
2. 只判断一次是否超过上一个点，原因同上。

第一次写题解有问题可以@我。

写题时距离 NOIP 只剩 3 天，用代码里 `rp++` 祝大家。\
~~求灌注~~

---

